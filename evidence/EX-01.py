"""Recompute the paired example from the frozen observations."""
import csv
from pathlib import Path


def load(path: Path) -> dict[str, tuple[int, int]]:
    tasks = {}
    with path.open(newline="", encoding="utf-8") as source:
        reader = csv.reader(source, strict=True)
        if next(reader, None) != ["task", "solo", "team"]:
            raise SystemExit(f"{path.name}:1: expected task,solo,team")
        for row in reader:
            location = f"{path.name}:{reader.line_num}"
            if len(row) != 3 or any(x not in {"0", "1"} for x in row[1:]):
                raise SystemExit(f"{location}: expected a task and two binary outcomes")
            task, solo, team = row
            if not task.isascii() or not task.isalnum() or task in tasks:
                raise SystemExit(f"{location}: invalid or duplicate task {task!r}")
            tasks[task] = int(solo), int(team)
    if not tasks:
        raise SystemExit(f"{path.name}: no observations")
    return tasks


if __name__ == "__main__":
    tasks = load(Path(__file__).with_suffix(".csv"))
    solo = {task for task, (s, _) in tasks.items() if s}
    team = {task for task, (_, t) in tasks.items() if t}
    if len(team) <= len(solo) or not solo - team:
        raise SystemExit("EX-01 requires a higher Team total and a task solved only by Solo")
    print(r"""\begin{table}[ht]
  \centering
  \begin{tabular}{lcc}
    \hline
    Task & Solo & Team \\
    \hline""")
    outcome = ("fail", "pass")
    for task, (s, t) in tasks.items():
        print(f"    {task} & {outcome[s]} & {outcome[t]}", r"\\")
    print(r"""    \hline
  \end{tabular}
  \caption{Synthetic paired observations (EX-01).}
  \label{tab:EX-01}
\end{table}
""")
    print(f"Solo solves {len(solo)}/{len(tasks)} tasks and Team solves {len(team)}/{len(tasks)} tasks.")
    print(f"For example, only Solo solves task {min(solo - team)}.")
