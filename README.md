# The split G₂ case of Auslander's conjecture and homological dimension in real rank two

Peiwei Wu and Qian Peng  
December 27, 2026

[Manuscript](main.pdf) · [LaTeX source](main.tex) · [Exact checks](verify.py) · [MIT license](LICENSE)

## Results

**Theorem 1.** A properly discontinuous affine action on $\mathbb R^7$ whose linear part is Zariski dense in the standard representation of split $G_2$ has noncompact quotient. This answers [Abels–Margulis–Soifer, §8, Problem 2](https://arxiv.org/pdf/2011.12788#page=51) in the negative. Problem 1 on the full group $\mathrm{SO}(4,3)$ and the general dimension-seven Auslander conjecture are outside this conclusion.

**Theorem 2.** Let $G$ be a connected simple real Lie group of real rank two with finite center, $K$ maximal compact, $d=\dim(G/K)$, and $\Lambda<G$ discrete and torsion-free. If $H_{d-1}(\Lambda;\mathbb R)\ne0$, then $\Lambda$ contains a lattice in the unipotent radical of a proper real parabolic. In the absence of such a lattice, a noncompact symmetric quotient implies $\mathrm{hd}_{\mathbb Z}\Lambda\le d-2$, with arbitrary integral coefficient modules.

**Corollary 3.** For $\Lambda$ of infinite covolume this bound holds if its adjoint image is Zariski dense or it is contained in a cocompact lattice. For real rank two and finite center, the first case proves [Connell–McReynolds–Wang, Conjecture 1](https://arxiv.org/pdf/2504.18923#page=2). The cocompact-lattice case recovers their Conjecture 2 in this range, previously established by [X. Peng, Theorem 3.4](https://hexagonmath.org/pdf/2612.03171v1#page=8). Neither case requires finite generation.

**Corollary 12.** An affine crystallographic group in any dimension is virtually solvable if the connected affine Zariski closure has at most one noncompact simple Levi factor and any such factor is of split type $G_2$.

## Reading the proof

Section 2 gives the affine reduction. Lemma 4 proves a sharp bound of three on the dimension of the connected Malcev hull of a discrete subgroup of a maximal unipotent group of split $G_2$ admitting a properly discontinuous affine lift to the seven-dimensional module. A rank-three abelian example attains the bound. Sections 3 and 4 move codimension-one homology into the thin part and map the lifted thin part to a graph. Sections 5–7 analyze the stabilizers. Section 8 assembles the proof, passes from real to arbitrary coefficients and gives a shorter route to Theorem 1. Section 9 applies the rank-two bound to the homogeneous space obtained after a solvable quotient.

Theorem 1 is independent of arithmeticity. The Zariski-dense case of Corollary 3 uses [Benoist–Miquel](https://doi.org/10.1215/00127094-2019-0082). Corollary 12 also uses [Tomanov's reduction](https://arxiv.org/pdf/1507.08179) and Margulis' first cohomology theorem.

## Reproduction

Run both commands in this directory. The bibliography is part of the LaTeX source. Tectonic may fetch its TeX resources on the first run. The verifier uses only the Python 3 standard library.

~~~sh
tectonic main.tex
OMP_NUM_THREADS=1 python3 verify.py
~~~

The script checks the Chevalley–Serre relations, the invariant form, the six positive root matrices and all 15 bracket pairs. For equation (3), rational elimination gives rank 11 in 21 variables. The possible central values form the two-dimensional image of $F$. The script checks the two triangular identities inside the Heisenberg ideal by multilinearity and the commuting lifts and coordinate changes in the sharp example. It also tests all 15 pairs of positive roots of split $G_2$ for nonproportionality and all 63 nonempty subsets for nonzero sums.

The proof does not rely on these computations. They do not verify the Malcev hull argument, the geometric and homological steps, the general restricted root argument, or the arbitrary-dimensional application.

Correspondence may be addressed to [Qian Peng](mailto:qianpeng@student.unimelb.edu.au).
