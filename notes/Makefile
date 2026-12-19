SOURCES := $(wildcard *.tex core/*.tex supporting/*.tex others/*/*.tex)
PDFS := $(SOURCES:.tex=.pdf)

.PHONY: all clean

all: $(PDFS)

%.pdf: %.tex Makefile
	mkdir -p build/$(@D)
	latexmk -pdf -pdflatex='pdflatex %O %S' -no-shell-escape \
		-interaction=nonstopmode -halt-on-error -file-line-error -outdir=build/$(@D) $<
	cp build/$@ $@

clean:
	$(RM) -r build
	$(RM) $(PDFS)
