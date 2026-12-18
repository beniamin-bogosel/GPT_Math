# Mathematical results

Research notes by [Beniamin Bogosel](https://beniamin-bogosel.github.io/), Aurel Vlaicu University of Arad ([email](mailto:beniamin.bogosel@uav.ro)), with papers, references and reproducible supplementary calculations. Each result has its own directory under [`Results`](Results). LaTeX manuscript sources and auxiliary build files are excluded from version control; the finished PDFs include references.

Read the numbered abstracts in [Abstracts.md](Abstracts.md).

| No. | Result | Paper | References and verification |
| --- | --- | --- | --- |
| 1 | Meissner Conjecture Work | [PDF](Results/MeissnerConjecture/MeissnerConjectureWork.pdf) | References and verification details in the PDF |
| 2 | Area-minimizing polygons with a regular difference body | [PDF](Results/RegularDifferenceBody/discrete_area_m3n.pdf) | References and complete proof in the PDF |
| 3 | The spherical cube and the least-perimeter partition of the sphere into six equal areas | [PDF](Results/SphericalCube/Spherical_cube_paper.pdf) | [Python checker](Results/SphericalCube/check_cube.py) for Section 7 and Appendix A |
| 4 | Strongly critical generators of area-minimizing Meissner polyhedra | [PDF](Results/StrongCriticality/Strong_criticality.pdf) | [Interval checker and verification log](Results/StrongCriticality) |
| 5 | The Blaschke–Lebesgue problem in three dimensions | [PDF](Results/BL3D_developed/Blaschke_Lebesgue3D.pdf) | Geometric exposition of Mingchang Liu's proof with [figures](Results/BL3D_developed/source/figures) |

Run `make check` to verify the scalar inequalities in papers 3 and 4 with Python 3.9 or later. The checks use only the standard library.

- **Spherical cube** — `make check-cube` runs both parameter sets from Section 7.
- **Strong criticality** — `make check-strong` runs the [interval checker](Results/StrongCriticality/verify_rectangle.py) for V5 and V11. Section V12 explains the calculation and the [verification log](Results/StrongCriticality/verification.txt) records the expected output.

With the local LaTeX sources and figures available, `make pdf` rebuilds papers 3–5 using pdfLaTeX. Use `make pdf-cube`, `make pdf-strong` or `make pdf-bl3d` to build one paper.

The manuscripts acknowledge assistance from OpenAI GPT models. The author retains responsibility for the content.
