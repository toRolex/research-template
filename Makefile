.PHONY: check verify paper

check: verify paper

verify:
	shasum -a 256 -c evaluation/checksums.sha256

paper:
	mkdir -p build
	cd paper && latexmk -pdf -Werror -halt-on-error -interaction=nonstopmode -outdir=../build main.tex
