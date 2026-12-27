# How much can any blind three-pair protocol gain?

Imagine trying to improve the [chiral filter](protocol.md) by keeping only exceptionally favorable measurement records. Even an arbitrarily small chance of acceptance cannot raise its worst-case conditional fidelity. In fact, at the optimum the only freedom in the successful operation is how often to keep each of the two chiral outcomes.

## Two sharp guarantees

Take three independent pairs, one common unknown physical Bell target, and one output pair. Use squared overlap. Allow any local operations and classical communication (LOCC) without additional entanglement. Optimize the **minimum conditional fidelity** over the promised inputs, requiring positive success on each. The successful operation includes all retained records and any corrections. The bound even allows knowledge of the noise parameter or floor.

* For [identical isotropic inputs](model.md) of visibility $`1/3\lt p\lt1`$, the optimum is
  $`F_{\rm iso}=(1+7p^2)/[4(1-p+2p^2)]`$.
* For [maximally mixed marginals](anisotropic-noise.md), a shared Bell eigenvector and individual fidelities at least $`w`$ to it, where $`1/2\lt w\lt1`$, put $`r=1-w`$. The optimum is

```math
F_{\rm floor}=
\frac{3w^3+r^3}{3w^3+r^3+w^2r+3wr^2}.
```

The [isotropic calculation](algebra.md) and [worst axes](anisotropic-noise.md) give both lower bounds with the same operation. At input fidelity 0.70 these guarantees are 11/14 and 22/29. The second also holds for mixtures satisfying the promise in every component. The independent extreme inputs remain available for its converse.

Both ceilings hold for the larger class of completely positive, trace-nonincreasing success maps with a Choi matrix positive under partial transpose (PPT) across laboratories. At either ceiling, every such optimal map has the form

```math
\mathcal E(T)=\sum_{s=\pm}\alpha_s K_s T K_s^\dagger,
\qquad 0\le\alpha_s\le1,
\quad K_s=C_s\otimes C_{-s}.
```

Thus accepting both branches fully maximizes success pointwise among optimal maps. For isotropic inputs this gives $`(p+1)(2p^2-p+1)/8`$. On the worst-axis example the success is $`(3w^3+r^3+w^2r+3wr^2)/6`$. This latter number describes that example. For an arbitrary allowed triple use its actual success probability. The proof does not optimize success at a *lower* required fidelity or constrain the implementation on rejection.

## Keep acceptance inside the average

Let $`P`$ be the canonical Bell projector. Use as input $`R`$ either the isotropic cube or the product of three states $`wP+rP_i`$ where $`P_i`$ applies a Pauli on Bob in the order $`Z,X,Y`$. Rotate each laboratory's input qubits and target half together, using independent Haar rotations for the two labs. All rotated instances satisfy the promise.

Use the unnormalized Choi convention, with the output first and the input transposed in the computational basis. Regroup by laboratory, each holding one output and three input slots. The tested gap for one instance at candidate ceiling $`F`$ is

```math
F s-N=\mathrm{Tr}\!\left[J\big((F I_4-P)\otimes R^{\mathsf T}\big)\right].
```

Here $`s`$ is success and $`N`$ is the unnormalized target overlap. A uniform improvement would make this strictly negative throughout the orbit. It suffices to prove that its average is nonnegative. This argument weights each conditional fidelity by its own acceptance. Every LOCC success map has PPT Choi matrix because its product Kraus branches give separable Choi terms, and positivity survives limits.

Transfer the rotations to the Choi matrix. The input representations are conjugate. Applying $`iY`$ on each input slot converts them to ordinary spins, leaving the test unchanged since simultaneous spin flips on a pair preserve the four Bell projectors. The average is now independent local twirling on four spins per laboratory. It preserves positivity and PPT. We have made no assumption that the original protocol was covariant or preserved clean inputs.

## Reduce four spins to small matrices

Number the output 0 and inputs 1 through 3. Write $`(ij)`$ for the unnormalized vector with one down spin at $`i`$ minus the one at $`j`$, leaving unused spins up. Products on disjoint pairs mean tensor products in slot order. Use the following real highest-weight columns $`B_j`$.

| Spin | Columns | Multiplicity |
|---|---|---|
| 0 | $`(01)(23), (02)(31)`$ | 2 |
| 1 | $`(01), (02), (03)`$ | 3 |
| 2 | All up | 1 |

The total raising operator kills each column. Their independence and the dimension count $`2+3\cdot3+5=16`$ give the complete decomposition. For total lowering operator $`L`$ define

```math
U_{jh}=\frac{L^h B_j}{h!\sqrt{\binom{2j}{h}}},
\qquad 0\le h\le 2j.
```

The denominator follows by multiplying the successive squared ladder factors $`(2j-h)(h+1)`$. The columns need not be orthonormal. By Schur's lemma each twirled block is the average of the congruences of one multiplicity matrix $`C_{ab}`$ by $`U_{ah}\otimes U_{bk}`$ over both magnetic indices. Each $`C_{ab}`$ and its Bob transpose $`C_{ab}^\Gamma`$ are positive semidefinite. Indeed the local changes of basis are real and invertible when all columns are assembled, so the inverse congruences preserve both conditions.

To contract a local string $`T`$ against that block use

```math
D_j(T)=\frac{1}{2j+1}\sum_h U_{jh}^{\mathsf T} T U_{jh}.
```

Consequently all the matrices needed below have order at most nine. The nonorthogonal coordinates are used on opposite sides of a trace pairing. In particular one must not replace the coefficient matrix by the raw compression of the Choi matrix.

## An exact polynomial certificate

The following specifies every matrix in the proof. [The verifier](../verification/check_optimum.py) performs the finite sign tests in rational arithmetic. The positive parameter $`t`$ puts the entire open interval into a single polynomial test. Write $`F=A/D`$ and the attenuation of an affected Pauli component as $`y/z`$.

| Quantity | Isotropic | Three orthogonal axes |
|---|---|---|
| $`t`$ | $`(3p-1)/(1-p)`$ | $`(2w-1)/(1-w)`$ |
| $`(y,z)`$ | $`(1+t,3+t)`$ | $`(t,2+t)`$ |
| $`A`$ | $`(z^2+7y^2)/4`$ | $`3(t+1)^3+1`$ |
| $`D`$ | $`z^2-zy+2y^2`$ | $`A+(t+1)^2+3(t+1)`$ |

Use all four-slot strings over the real matrices $`I,Z,X,ZX`$. The canonical Bell projector is one fourth the sum of the four equal-matrix tensor squares, including a **plus** sign for $`ZX=iY`$. Transposing both members of an input pair cancels any minus signs. In the isotropic case count every nonidentity input position. In the orthogonal case count only nonidentity input positions different from their assigned axis. Conjugation by the assigned Pauli preserves that axis and negates the other two, giving attenuation $`2w-1`$ there.

For a fixed spin pair $`a,b`$, let $`R_{1k}`$ sum $`D_a(T)\otimes D_b(T)`$ over strings with count $`k`$. Let $`R_{0k}`$ restrict that sum to output identity. The block of the averaged test multiplied by $`256z^3 D`$ is

```math
W(t)=\sum_{k=0}^3 z^{3-k}y^k(4A R_{0k}-D R_{1k}).
```

For each power $`l`$ split its coefficient as $`W_l=X_l+Y_l^\Gamma`$. The following rules define $`Y_l`$ in order of precedence. Use $`a\le b`$ by exchanging laboratories. Real symmetry makes partial transpose on either side equivalent.

1. For $`l=0`$ or spins 00 use $`W_l^\Gamma`$.
2. For spins 01 in the orthogonal case at powers 1 and 2 use $`64H/9`$.
3. For spins 11 in the orthogonal case at powers 1 through 4 use $`64G/9`$ times the respective entries of $`(1,3/2,1,1/4)`$.
4. For spins 11 use $`V`$ times $`(288,224,80,8)`$ at isotropic powers 1 through 4, or $`8V`$ at orthogonal power 5.
5. Otherwise use zero.

In lexicographic order starting at zero, $`H`$ vanishes outside rows and columns $`1,2,3,5`$. On them it is

```math
\begin{pmatrix}
210&78&78&-78\\
78&120&-78&-120\\
78&-78&210&78\\
-78&-120&78&120
\end{pmatrix}.
```

Index $`G`$ by ordered pairs from three letters. Rows or columns with repeated letters vanish. For the rest assign 98 to identical pairs, −77 to reversed pairs, 40 if just the first or just the last letter agrees, and −43 otherwise. Finally, with $`e=(1,1,1)^{\mathsf T}`$ and coordinate columns $`e_i`$, set

```math
V=\frac43\sum_i v_i v_i^{\mathsf T},\qquad
v_i=e\otimes e_i-e_i\otimes e.
```

**Finite check.** Form $`X_l=W_l-Y_l^\Gamma`$. For both matrices of every split, all coefficients of $`\det(xI+M)`$ are nonnegative. This is a finite arithmetic criterion because the matrices are real symmetric and a negative eigenvalue would give a positive root. There are six spin pairs, six isotropic powers and seven orthogonal powers, hence 78 splits. At power two the ranks of $`X_2`$ in order 00, 01, 02, 11, 12, 22 are $`0,6,2,9,3,1`$ in both tests. These checks involve no fitted tolerance. The code recomputes the matrices from the spin columns and tests the coefficient signs and ranks.

Every coefficient pairs nonnegatively with the allowed Choi block, since

```math
\mathrm{Tr}(C W_l)=\mathrm{Tr}(C X_l)
  +\mathrm{Tr}(C^\Gamma Y_l)\ge 0.
```

Summing with positive powers of $`t`$ proves both upper bounds.

## Why equality forces chirality

At a uniform optimum every tested gap is nonpositive, so the average vanishes. The full ranks just given eliminate all sectors except 00. Sector traces are invariant under the twirl. Positivity therefore removes these sectors and their cross terms from the original Choi matrix too. On the remaining spin-zero sector the twirl acts trivially.

In both models the kernel of $`Y_2`$ in 00 is the span of $`(1,1,1,0)`$ and $`(-1,0,0,1)`$. Thus $`C_{00}^\Gamma`$ is supported on the two product rays $`h_\pm\otimes h_\pm`$ where

```math
h_\pm=(1,\exp(\pm i\pi/3))^{\mathsf T}.
```

Indeed the second component of each column solves $`u^2-u+1=0`$. The physical vectors $`B_0h_\pm`$ are orthogonal with squared norm six, using the Gram matrix with diagonal four and off-diagonal minus two. A coherence between the two product rays would give, upon transposing back, a two-dimensional block with zero diagonal and nonzero off-diagonal entries on the cross rays. This contradicts positivity. Thus only incoherent opposite signs remain.

Undo the input spin flips and reshape each local vector divided by $`\sqrt3`$ into a two-row map. Cycling the inputs cycles the two singlet products and their negative sum. Its two nontrivial eigenlines are precisely these columns. Equivalently, in the real orthonormal multiplicity basis of the [protocol](protocol.md), a cyclic rotation has the two circular eigenvectors. The norm fixes the coisometry normalization, giving $`C_\pm`$ up to phases and ordering. Trace nonincrease bounds each weight separately because the branch effects are orthogonal projections. This proves the asserted form of the pooled successful operation. Keeping both outcomes preserves the heterogeneous output promise for another round.

[Scientific route](README.md) · [Why real filters fail](chirality.md) · [Finite budgets](resources.md)
