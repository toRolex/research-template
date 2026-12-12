"""Check the template's explicit-only skills and local Markdown routing graph."""
import re
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / ".agents/skills"
GUIDE = ROOT / "docs/guide"
MODE = SKILLS / "research-mode"
# Leave other project skills and their invocation policies to the researchers.
owned = {
    "setup-research", "research-help", "research-mode",
    "research-literature", "research-design", "research-run", "research-analysis",
    "create-research-verification", "maintain-research-verification", "evidence-impact",
    "research-writing", "research-review",
}
errors = []


def check(condition, path, message):
    if not condition:
        errors.append(f"{path.relative_to(ROOT)}: {message}")


def links(path):
    # Our guide and skill files use inline links, with sample prompts in fenced blocks.
    body = re.sub(r"^```.*?^```", "", path.read_text(), flags=re.M | re.S)
    if path.is_relative_to(SKILLS):
        for ref in re.findall(r"`([a-z][a-z0-9_-]*/(?:SKILL|playbooks/[a-z0-9_-]+)\.md)`", body):
            check(ref in upstream, path, f"unknown pstack path {ref}, see docs/pstack-audit.md")
    for url in re.findall(r"\]\(([^)]+)\)", body):
        local = url.split("#")[0]
        if not local or "://" in local:
            continue
        target = (path.parent / local).resolve()
        check(target.is_relative_to(ROOT) and target.exists(), path, f"broken link {url}")
        yield target


# The pinned upstream paths in the audit double as an offline index.
audit = (ROOT / "docs/pstack-audit.md").read_text()
upstream = set(re.findall(r"/pstack/skills/([^)]+)\)\s*\|\s*(?:直接|条件)\s*\|", audit))
folders = {SKILLS / name for name in owned}
graph = {p: set(links(p)) for base in folders | {GUIDE} for p in base.rglob("*.md")}
skills = {folder / "SKILL.md" for folder in folders}
for path in skills:
    if not path.is_file():
        check(False, path, "missing skill")
        continue
    header = path.read_text().split("---", 2)
    check(len(header) == 3 and not header[0], path, "expected YAML frontmatter")
    if len(header) != 3:
        continue
    meta = yaml.safe_load(header[1]) or {}
    check(meta.get("name") == path.parent.name, path, "name must match directory")
    check(meta.get("description", "").strip(), path, "missing description")
    check(meta.get("disable-model-invocation") is True, path, "must be explicit-only")
    policy = path.parent / "agents/openai.yaml"
    config = yaml.safe_load(policy.read_text()) if policy.exists() else {}
    check(config.get("policy", {}).get("allow_implicit_invocation") is False,
          policy, "must disable implicit invocation in Codex")

pending = [MODE / "SKILL.md"]
seen = set()
while pending:
    current = pending.pop()
    if current in seen:
        continue
    seen.add(current)
    pending.extend(p for p in graph.get(current, ()) if p.is_relative_to(SKILLS))
for p in graph:
    if p.is_relative_to(SKILLS) and p.relative_to(SKILLS).parts[0] not in {"setup-research", "research-help"}:
        check(p in seen, p, "unreachable from research-mode")
for folder in ("playbooks", "principles"):
    check(any((MODE / folder).glob("*.md")), MODE / folder, "empty routing layer")

index = GUIDE / "README.md"
pages = sorted(p for p in graph.get(index, ()) if p.parent == GUIDE and p != index)
check([p.name.split("-")[0] for p in pages] == [f"{i:02}" for i in range(1, 13)], index, "expected chapters 01 to 12")
if errors:
    raise SystemExit("\n".join(errors))
print(f"Checked {len(skills)} skills and {len(pages)} guide chapters")
