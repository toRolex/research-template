.PHONY: check verify paper

RESULTS := sections/results.tex

check: verify paper

verify:
	shasum -a 256 -c evidence/checksums.sha256
	mkdir -p build
	uv run --no-project python evidence/EX-01.py > build/EX-01.tex
	diff -u paper/$(RESULTS) build/EX-01.tex

paper:
	mkdir -p build
	cd paper && latexmk -pdf -recorder -Werror -halt-on-error -interaction=nonstopmode -outdir=../build main.tex
	@grep -Fxq -e 'INPUT $(RESULTS)' -e 'INPUT ./$(RESULTS)' -e 'INPUT $(CURDIR)/paper/$(RESULTS)' build/main.fls || \
	  { echo "main.tex did not read $(RESULTS). Include the verified results or update RESULTS." >&2; exit 1; }
