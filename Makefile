.PHONY: all pdf check clean
all: pdf

cube := Results/SphericalCube
paper := Spherical_cube_paper

check:
	python3 -I $(cube)/check_cube.py
	python3 -I $(cube)/check_cube.py --ranges

pdf: $(cube)/$(paper).tex $(cube)/check_cube.py
	mkdir -p $(cube)/build
	cd $(cube) && for pass in 1 2 3; do \
		pdflatex -halt-on-error -output-directory=build $(paper).tex || exit 1; \
	done
	cp $(cube)/build/$(paper).pdf $(cube)/

clean:
	$(RM) $(addprefix $(cube)/build/$(paper).,aux log out pdf)
