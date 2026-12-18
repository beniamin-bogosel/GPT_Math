# The Blaschke–Lebesgue problem in three dimensions

[Read the manuscript](Blaschke_Lebesgue3D.pdf), a geometric exposition
of Mingchang Liu's proof.

## Compilation

The main document `Blaschke_Lebesgue3D.tex` is kept locally and excluded
from version control. With the source available, run `make pdf-bl3d`
from the repository root or follow the steps below.

Use pdfLaTeX with a TeX distribution that includes geometry, fontenc,
amsmath, amsthm, newtxtext, newtxmath, microtype, cite, graphicx,
TikZ, xcolor and hyperref. A full TeX Live installation works.

Run the following command three times from this folder to resolve the
references and bookmarks.

    pdflatex -interaction=nonstopmode -halt-on-error Blaschke_Lebesgue3D.tex

Keep the ten figure files in source/figures/ at their current paths.
The remaining figures and the bibliography are embedded in the LaTeX
source. No separate bibliography or figure generation step is needed.
