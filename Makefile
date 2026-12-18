.PHONY: all pdf pdf-cube pdf-strong pdf-bl3d check check-cube check-strong clean
all: pdf

cube := Results/SphericalCube
strong := Results/StrongCriticality
bl3d := Results/BL3D_developed

check: check-cube check-strong

check-cube:
	python3 -I $(cube)/check_cube.py
	python3 -I $(cube)/check_cube.py --ranges

check-strong:
	python3 -I $(strong)/verify_rectangle.py

pdf: pdf-cube pdf-strong pdf-bl3d
pdf-cube: $(cube)/Spherical_cube_paper.tex $(cube)/check_cube.py
pdf-strong: $(strong)/Strong_criticality.tex
pdf-bl3d: $(bl3d)/Blaschke_Lebesgue3D.tex

pdf-cube pdf-strong pdf-bl3d:
	mkdir -p $(<D)/build
	cd $(<D) && for pass in 1 2 3; do \
		pdflatex -halt-on-error -output-directory=build $(<F) || exit 1; \
	done
	cp $(<D)/build/$(<F:.tex=.pdf) $(<D)/

clean:
	$(RM) $(addprefix $(cube)/build/Spherical_cube_paper.,aux log out pdf)
	$(RM) $(addprefix $(strong)/build/Strong_criticality.,aux log out pdf)
	$(RM) $(addprefix $(bl3d)/build/Blaschke_Lebesgue3D.,aux log out pdf)
