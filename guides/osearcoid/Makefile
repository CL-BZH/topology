# Build the guide:  make      (builds the book first: the guide reads its
#                              chapter and result numbers from main.aux)
LATEXMK = latexmk -pdf -interaction=nonstopmode -halt-on-error

.PHONY: all book clean

all: book
	$(LATEXMK) main.tex

book:
	$(MAKE) -C ../../book all

clean:
	latexmk -c main.tex
	find chapters -name '*.aux' -delete
