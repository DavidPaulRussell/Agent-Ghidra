# Equations - UPS-006

The classical image that accompanies this repository (CLASSICAL_IMAGE.svg) is not an illustration of a slogan. It is drawn from the four rails below, and each rail states the same object at a different resolution.

| rail | what it fixes |
| --- | --- |
| I | the operational contract: symbols, units, what the mechanism does |
| II | the exact linear-algebraic form, with the space it acts on and the property that makes it exact |
| III | the 8S coupled-mechanics image on the lattice |
| IV | the continuum image on C, with boundary conditions |

## E12 - Quality space and representation geometry

*Exact linear* - class T9/D9 - Schoenberg embedding and the metric of representations - indicator HOT-4

### Rail I - Classical statement

$$
d_{ij}^{2}=\|x_i-x_j\|^{2},\qquad (1-\varepsilon)\|x-x\'\|^{2}\le\|R(x-x\')\|^{2}\le(1+\varepsilon)\|x-x\'\|^{2},\qquad \mathrm{aniso}=\frac{\|\sum_i u_i\|^{2}-n}{n(n-1)}
$$

The Gram matrix, effective rank, participation ratio, anisotropy and a collapse flag are computed; random projection keeps squared distances within a factor 1 +- epsilon with high probability.

### Rail II - Linear-algebraic form

$$
B=-\tfrac12 J D^{(2)}J,\ \ J=I-\tfrac1n\mathbf 1\mathbf 1^{\top};\qquad D\ \text{Euclidean}\iff B\succeq0,\qquad \dim=\operatorname{rank}B,\qquad \mathrm{aniso}=\frac{\mathbf 1^{\top}(G_u-I)\mathbf 1}{n(n-1)}
$$

Classical scaling turns squared distances into a Gram matrix by a linear map; Schoenberg makes Euclidean embedding a linear matrix inequality, with dimension equal to the rank. Anisotropy is linear in the cosine Gram matrix.

### Rail III - 8S coupled-mechanics image

$$
g^{(3)}_{ij}\le g^{(5)}_{ij},\ \ \delta^{(8)}\ \text{a metric}\ \leftrightarrow\ d_{ij}^{2}=B_{ii}+B_{jj}-2B_{ij}
$$

On the lattice the same object appears as a coupled mechanical system: each of the eight S coordinates is a degree of freedom, the coupling is the operator above, and the fixed points of the flow are the states the classical statement selects.

### Rail IV - Continuum image

$$
d_g(z,z\')=\inf_\Gamma\int_0^{1}\|\dot\Gamma\|_{G_5}\,dt,\qquad \|\nabla d_g\|_{G_5^{-1}}=1\ \text{a.e.},\qquad \text{JND}:\ \{\delta c:\ \delta c^{\top}G_5\,\delta c\le1\}
$$

### What the continuum adds

Because G5 is constant and the cube convex, geodesics are straight lines and the quality space is flat. The just-noticeable-difference ellipsoid is the model discrimination threshold: two contents differ noticeably when their difference leaves the unit ball of G5.

### Indicator, template, coverage

| field | value |
|---|---|
| indicator | HOT-4 |
| template | EUV (Fisher-Rao distance) |
| covers | SCA 1, 4, 5, 53; SSC 34, 42, 43, 48, 49, 51, 100-104, 107; SLLM 002, 003, 005, 006, 030, 033-035, 038 |
| keywords | embedding, representation, geometr, metric, distance, manifold, vector space, latent, cluster, dimension, topolog, shape, semantic space |

## Secondary mechanisms

These are carried by the same repository and scored lower against it. They are stated briefly: the full development of each lives in the catalogue-level [EQUATIONS_INDEX.md](../../EQUATIONS_INDEX.md).

### E22 - Ablation and attribution

Ablation and Shapley attribution are linear maps of the value function, and their continuum form is the Aumann-Shapley integral. (exact linear, class T1/D1).

$$
\varphi(a v+b u)=a\varphi(v)+b\varphi(u),\qquad \sum_i\varphi_i(v)=v(N)-v(\varnothing),\qquad \Delta\ \text{is a linear map of}\ v
$$

### E17 - Contradiction and consistency

A set of linear claims is contradictory exactly when some combination of them reads 0 = 1, and that combination is a certificate. (exact linear; over f2 for polarity claims, class T5/D5).

$$
Ax=b\ \text{unsolvable}\iff\exists\,y:\ A^{\top}y=0,\ b^{\top}y\neq0\iff\operatorname{rank}[A\,|\,b]=\operatorname{rank}A+1,\qquad \operatorname{supp}y=\text{the conflicting claims}
$$

## Why these equations and not others

The classifier scored all twenty-two mechanisms against the text of the source repository. The ranking for this repository was:

E11 (1.5), E16 (1.0), E5 (0.8), E15 (0.5)

A score is a reading of vocabulary, not a proof of structure. The repository therefore states the binding in the open, in AGENTSPEC.md, under *declared*.
