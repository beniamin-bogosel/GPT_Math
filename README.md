# Mathematical results

Research notes by [Beniamin Bogosel](https://beniamin-bogosel.github.io/), Aurel Vlaicu University of Arad ([email](mailto:beniamin.bogosel@uav.ro)), with papers, references and reproducible supplementary calculations. Each result has its own directory under [`Results`](Results). LaTeX manuscript sources and auxiliary build files are excluded from version control; the finished PDFs include references.

Read the numbered abstracts in [Abstracts.md](Abstracts.md).

| No. | Result | Paper | References and verification |
| --- | --- | --- | --- |
| 1 | Meissner Conjecture Work | [PDF](Results/MeissnerConjecture/MeissnerConjectureWork.pdf) | References and verification details in the PDF |
| 2 | Area-minimizing polygons with a regular difference body | [PDF](Results/RegularDifferenceBody/discrete_area_m3n.pdf) | References and complete proof in the PDF |
| 3 | The spherical cube and the least-perimeter partition of the sphere into six equal areas | [PDF](Results/SphericalCube/Spherical_cube_paper.pdf) | [Python checker](Results/SphericalCube/check_cube.py) for Section 7 and Appendix A |

Run both sets of scalar inequality checks for the spherical cube paper with `make check`. They use only the Python 3.8+ standard library. With the local LaTeX source available, `make pdf` rebuilds the paper using pdfLaTeX.

The manuscripts acknowledge assistance from OpenAI GPT models. The author retains responsibility for the content.
