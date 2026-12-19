# Balanced circle contacts for all outerplanar graphs

Köksal Berkay Denktaş · [ORCID 0009-0008-9261-1007](https://orcid.org/0009-0008-9261-1007)

Preprint DOI [`10.5281/zenodo.25424499`](https://doi.org/10.5281/zenodo.25424499).

[Read the paper (PDF)](paper/Denktas%20-%20Balanced%20circle%20contacts%20for%20all%20outerplanar%20graphs.pdf)

## What the paper proves

A circle-contact drawing represents each vertex by a disk. Two disks touch exactly when their vertices are joined by an edge, and interiors are disjoint. A drawing is balanced if the ratio of the largest to the smallest radius is bounded by a polynomial in the number of vertices. Alam, David Eppstein, Goodrich, Kobourov and Pupyrev asked whether every outerplanar graph admits such a drawing. [Original paper](https://arxiv.org/abs/1408.4902)

The answer is yes. For an outerplanar graph on `n` vertices the paper gives an exact representation with radii between `2^(-107) n^(-26)` and `1`. In the same drawing, the gap between any two disks whose vertices are nonadjacent is at least `2^(-444) n^(-104)`.

The proof adds layers of auxiliary vertices around the graph. Every original vertex is reachable from a normalized disk in logarithmically many steps. Along such a path the Ring Lemma bounds a neighbor's radius using the degree of the starting vertex for that step. The auxiliary vertices have degree at most seven, while the original vertices can have arbitrarily large degree.

## Reproduce the checks

Run `./check.sh` with Python 3 and Lean 4.36.0. Elan uses the version in `lean-toolchain`. Set `LEAN=/path/to/lean` to use an existing Lean 4.36.0 binary.

- `BalancedCircle.lean` checks constants, the radius comparison along an abstract chain, and finite layer certificates.
- `verify.py` constructs the combinatorial augmentation for 530 finite inputs and checks 94,858 oriented triangles, together with the path and degree bounds.
- The [manuscript](paper/paper.tex) proves the general augmentation, geometric radius and gap bounds. To build the PDF, run `pdflatex paper.tex` twice from `paper/`.

## License

[Creative Commons Attribution 4.0 International](LICENSE).
