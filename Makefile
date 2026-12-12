.PHONY: check verify paper

check: verify paper

verify:
	shasum -a 256 -c evidence/checksums.sha256
	mkdir -p build
	uv run --no-project python evidence/EX-01.py > build/EX-01.tex
	diff -u paper/sections/results.tex build/EX-01.tex

paper:
	mkdir -p build
	cd paper && latexmk -pdf -Werror -halt-on-error -interaction=nonstopmode -outdir=../build main.tex
