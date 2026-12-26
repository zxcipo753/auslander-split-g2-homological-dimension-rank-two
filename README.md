# The split G₂ case of Auslander's conjecture and homological dimension in real rank two

Peiwei Wu and Qian Peng · December 27, 2026 · Version 1.1.0

[Manuscript](main.pdf) · [LaTeX source](main.tex) · [Lean 4 companion](auslander-split-g2-lean4-l116.tar.xz) · [Exact checks](verify.py) · [Citation](CITATION.cff) · [Checksums](SHA256SUMS.txt) · [MIT license](LICENSE)

[Zenodo concept DOI](https://doi.org/10.5281/zenodo.25669823) · [First release, v1.0.0](https://doi.org/10.5281/zenodo.25669824) · [Repository](https://github.com/zxcipo753/auslander-split-g2-homological-dimension-rank-two)

Version 1.1.0 adds the Lean 4 companion. The paragraph on [page 7](main.pdf#page=7) describes its scope. All theorem statements and proofs are unchanged.

## Results

**Theorem 1.** A properly discontinuous affine action on $\mathbb R^7$ whose linear part is Zariski dense in the standard representation of split $G_2$ has noncompact quotient. This answers [Abels–Margulis–Soifer, §8, Problem 2](https://arxiv.org/pdf/2011.12788#page=51) in the negative. Problem 1 on the full group $\mathrm{SO}(4,3)$ and the general dimension-seven Auslander conjecture are outside this conclusion.

**Theorem 2.** Let $G$ be a connected simple real Lie group of real rank two with finite center, $K$ maximal compact, $d=\dim(G/K)$, and $\Lambda<G$ discrete and torsion-free. If $H_{d-1}(\Lambda;\mathbb R)\ne0$, then $\Lambda$ contains a lattice in the unipotent radical of a proper real parabolic. In the absence of such a lattice, a noncompact symmetric quotient implies $\mathrm{hd}_{\mathbb Z}\Lambda\le d-2$, with arbitrary integral coefficient modules.

**Corollary 3.** For $\Lambda$ of infinite covolume this bound holds if its adjoint image is Zariski dense or it is contained in a cocompact lattice. For real rank two and finite center, the first case proves [Connell–McReynolds–Wang, Conjecture 1](https://arxiv.org/pdf/2504.18923#page=2). The cocompact-lattice case recovers their Conjecture 2 in this range, previously established by [X. Peng, Theorem 3.4](https://hexagonmath.org/pdf/2612.03171v1#page=8). Neither case requires finite generation.

**Corollary 12.** An affine crystallographic group in any dimension is virtually solvable if the connected affine Zariski closure has at most one noncompact simple Levi factor and any such factor is of split type $G_2$.

## Reading the proof

Section 2 gives the affine reduction. Lemma 4 proves a sharp bound of three on the dimension of the connected Malcev hull of a discrete subgroup of a maximal unipotent group of split $G_2$ admitting a properly discontinuous affine lift to the seven-dimensional module. A rank-three abelian example attains the bound. Sections 3 and 4 move codimension-one homology into the thin part and map the lifted thin part to a graph. Sections 5–7 analyze the stabilizers. Section 8 assembles the proof, passes from real to arbitrary coefficients and gives a shorter route to Theorem 1. Section 9 applies the rank-two bound to the homogeneous space obtained after a solvable quotient.

Theorem 1 is independent of arithmeticity. The Zariski-dense case of Corollary 3 uses [Benoist–Miquel](https://doi.org/10.1215/00127094-2019-0082). Corollary 12 also uses [Tomanov's reduction](https://arxiv.org/pdf/1507.08179) and Margulis' first cohomology theorem.

## What Lean 4 proves

The [L116 archive](auslander-split-g2-lean4-l116.tar.xz) contains a partial formalization (`paper_complete: false`).

- **Lemma 4, infinitesimal bound.** In the six-dimensional matrix algebra of Section 2, `maximum_dimension` proves that the largest dimension of a subalgebra admitting a linear cocycle $u$ with $Xp+u(X)\ne 0$ for every nonzero $X$ in the subalgebra and every $p$ is three.
- **Lemma 4, equality example.** The theorems `sharp_free` and `sharp_proper` prove that the explicit $\mathbb Z^3$-action on $\mathbb R^7$ is free and properly discontinuous.
- **Lemma 9, restricted roots.** For $A_2$, $B_2$, $BC_2$ and $G_2$ with positive integral orbit multiplicities, `Restricted.hyperplane_test` assumes $H\ne 0$, $(2\rho-\alpha)(H)=0$ and $\theta(H)=0$. It proves in particular that $m_\alpha=1$.

The paper supplies the Malcev hull argument and derives the two root equations. Lean covers parts of Lemmas 4 and 9. Theorems 1 and 2 and Corollaries 3 and 12 remain outside the formalization.

### Dimension hypothesis in Lemma 4

**P1 clarification for `LEAN_BUNDLE/SCOPE.md`, lines 60–64.** The archived summary omits the dimension hypothesis for `pivot_cases` and `obstruction`. Both require a bracket-closed subspace $S$ of **dimension at least four** ($\dim S\ge 4$). Under these hypotheses, `pivot_cases` proves that at least one of three pivot patterns occurs.

Over a field of characteristic zero, `obstruction` also assumes an ambient linear map $u$ whose restriction to $S$ is a cocycle. It proves that $F$ or $D$ belongs to $S$ and that the corresponding affine vector field has a zero. This point need not be fixed by the whole subalgebra.

The threshold is sharp. On the three-dimensional span of $D,E,F$, take $u(D)=-2e_5/3$, $u(E)=e_4$ and $u(F)=e_3$. The third coordinate of $Fp+u(F)$ is always $1$ and the fifth coordinate of $Dp+u(D)$ is always $-2/3$. Neither field vanishes. The Lean statements in `AuslanderSplitG2/Pivots.lean` and `AuslanderSplitG2/Obstruction.lean` already include the dimension bound.

## Checking the files

Check the distributed files before rebuilding the PDF. From this directory, unpack the archive and verify its contents with the Python standard library.

~~~sh
shasum -a 256 -c SHA256SUMS.txt
tar -xJf auslander-split-g2-lean4-l116.tar.xz
python3 -I -B LEAN_BUNDLE/check_hashes.py
~~~

The inner check verifies the inventory, file hashes and decompressed export. The manuscript hashes in `LEAN_BUNDLE/verification.json` identify the v1.0.0 reference used for the formalization. [SHA256SUMS.txt](SHA256SUMS.txt) covers the files distributed with v1.1.0.

The archived Linux run used Lean 4.35.0 and covered 20 modules and 174 source theorems. Its `nanoda_bin` log records 24,843 declarations including dependencies and zero errors. The axiom reports list only `propext`, `Classical.choice` and `Quot.sound`. The integrity check above does not replay proofs. The archive's `README.md` describes the separate replay procedure.

## Building the paper and running the exact checks

The bibliography is part of the LaTeX source. Tectonic may fetch its TeX resources on the first run. The verifier uses only the Python 3 standard library.

~~~sh
tectonic main.tex
python3 verify.py
~~~

The script checks the Chevalley–Serre relations, the invariant form, the six positive root matrices and all 15 bracket pairs. For equation (3), rational elimination gives ranks 11, 11 and 13 for the original system and its two augmentations. The possible central values form the two-dimensional image of $F$. The script evaluates the two triangular identities at binary parameter values on three basis vectors. Multilinearity extends these checks to all parameters. It also checks the commuting lifts and coordinate changes in the sharp example, all 15 pairs of positive roots of split $G_2$ for nonproportionality and all 63 nonempty subsets for nonzero sums.

The proof does not rely on these computations. They do not verify the Malcev hull argument, the geometric and homological steps, the general restricted root argument, or the arbitrary-dimensional application.

Correspondence may be addressed to [Qian Peng](mailto:qianpeng@student.unimelb.edu.au).
