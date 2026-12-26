[Science](README.md) · [Fixed dimension](crossover.md) · [Routing](routing.md) · [Checks](../verification/README.md)

# When the message grows with the count fluctuations

A random stabilizer code recovers almost perfectly once the number of
survivors exceeds a threshold by a growing margin. Could one encoder
also earn appreciable Bell probability below that threshold without
giving too much back above it? A comparison of two masks leaves room
for a score of one half. Comparing many masks of the **same code**
rules that out, even when every recovery score is fractional.

## Experiment and result

Let $`r`$ tend to infinity through the positive integers. Set

```math
\begin{aligned}
k&=2r,\qquad n=k^2,\qquad d=2^k,\\
p&=\frac12+\frac1{4k},\qquad h=\frac{n+k}{2}.
\end{aligned}
```

Encode one half of the normalized Bell vector
$`|\Phi_d\rangle=d^{-1/2}\sum_{i=1}^d|i,i\rangle`$ into $`n`$ labelled
qubits. The reference stays untouched. Each carrier survives independently
with probability $`p`$. Only the receiver learns the survivor set $`S`$.
The encoder is a channel chosen before the erasures. Each decoder is a
trace-preserving channel from its survivors to a $`d`$-dimensional output.
There is no feedback, preshared entanglement, side channel or postselection.
All transmitted labels count toward the $`n`$ carriers.

Write $`f_S`$ for the probability of passing the original Bell projection
after decoding on $`S`$, and $`F=\mathbb E f_S`$ for the score including
every branch. Let $`F_r^\star`$ be its supremum. With $`\Phi`$ the standard
normal distribution function, we obtain

```math
\begin{aligned}
\Phi(-1/2)&\le\liminf_r F_r^\star\\
&\le\limsup_r F_r^\star\lt 0.410914 .
\end{aligned}
```

The lower endpoint is about 0.308538. A nonvanishing gain over it
remains open for arbitrary encoders. The
[restricted converses](https://github.com/GoGoKo699/Quantum-Erasure-Converse/blob/main/science/restricted.md)
prove optimality at this endpoint for stabilizer encoders, including the
extension there with $`o(k)`$ additional Pauli rotations. Another sufficient
condition is $`o(k^2)`$ mean conditional information variance in the
pre-loss state. Independent erasures alone do not imply that condition.

## One fixed code achieves the benchmark

Pad the input with $`n-k`$ zeroes and apply a uniform Clifford. Ignoring
phases, the stabilizer contains $`2^{n-k}`$ Paulis. Its centralizer, the
Paulis commuting with every check, has size $`2^{n+k}`$. By transitivity
on nonidentity Paulis, a fixed one belongs to the latter outside the
stabilizer with probability

```math
\frac{2^{n+k}-2^{n-k}}{4^n-1}\lt 2^{k-n}.
```

For a prescribed mask with $`s`$ survivors there are $`4^{n-s}-1`$
nonidentity Paulis on the lost positions. If none belongs to that
difference of groups, all Paulis there compress to scalars on the code.
A Pauli anticommuting with a check compresses to zero. The products of
erasure error operators lie in the span of those Paulis and the identity,
so the quantum error correction criterion gives exact recovery.
Use a fixed replacement state on uncorrectable patterns.

A union bound gives a failure probability over code choice at most
$`\min(1,2^{n+k-2s})`$. Let $`B`$ be the physical binomial count and
$`b_*`$ its largest atom. At $`s=h+j`$ with $`j\ge0`$ the cost is at
most $`4^{-j}`$. Average over the masks first and fix a single code at
least as good as the ensemble average. Thus

```math
\begin{aligned}
F&\ge\Pr(B\ge h)-\frac43 b_*\\
&=\Phi(-1/2)-O(1/k).
\end{aligned}
```

Indeed $`X=(2B-n)/k`$ has mean $`1/2`$ and variance
$`1-1/(4k^2)`$, and the threshold is $`X=1`$. The Berry–Esseen error
is $`O(1/k)`$ since the Bernoulli parameters stay away from zero and one.
This also bounds the largest atom. The code is agreed in advance, so
there is no random code index to send.

## Costs of transferring a routing construction

In the [fixed-dimension construction](routing.md) the instrument outcome
selects the vacuum basis state. Its binary header has $`k`$ bits here.
With $`q`$ repetitions per bit and $`M`$ switches, the header and
excitation groups together occupy

```math
q\,[k+(M+1)(2^k-1)]
```

qubits before any bulk is allocated. The prescribed
$`q=\lfloor n^{1/4}\rfloor`$ spends order $`k^{3/2}`$ on the header
alone, exceeding the $`o(k)`$ overhead used in the count comparison
of that proof. For this repetition decoder the exact probability that
all bits are readable is $`[1-(1-p)^q]^k`$. For it to tend to one we
need $`k(1-p)^q\to0`$, equivalently
$`q\ln(1/(1-p))-\ln k\to+\infty`$. Even one qubit per excitation color
would exceed $`n`$ eventually. These costs describe this implementation.
They impose no universal header cost on other encoders.

There is a second limit to transferring results. For loss probability
$`e=1-p`$ the [fixed-loss comparison](https://github.com/GoGoKo699/Quantum-Erasure-Converse/blob/main/science/threshold.md)
chooses a constant strictly between $`e/(1-e)`$ and one. Here that ratio
is $`(2k-1)/(2k+1)`$. The available gap shrinks to zero. We use the
finite Bell overlap estimate below and derive the count limits anew.

## Opposite quantiles give one half

Purify the encoded state to $`\psi`$. For each mask take a decoder isometry
and contract the decoded system and reference with the Bell bra, leaving
all unused systems alone. Call the resulting contraction $`V_S`$. Then
$`P_S=V_S^\dagger V_S`$ is a positive contraction on one common space.
For $`v_S=P_S\psi`$,

```math
\langle\psi,v_S\rangle=f_S,\qquad \|v_S\|^2\le f_S .
```

For $`a=|S\cap T|`$ the [finite overlap calculation](https://github.com/GoGoKo699/Quantum-Erasure-Converse/blob/main/science/layers.md)
gives $`\|V_S V_T^\dagger\|\le 2^{a-k}`$. Indeed, contract the reference
indices and expand the common input in a basis. Each of its $`2^a`$
basis elements contributes a product of two contractions divided by
$`d`$. Multiplying by the outer contractions bounds the inner product
of the vectors. Also, the operator stacking $`V_S,V_T`$ has squared
norm at most $`1+2^{a-k}`$, since its block Gram matrix has diagonal
blocks bounded by identity and off-diagonal norm at most $`2^{a-k}`$.
Consequently

```math
\begin{aligned}
|\langle v_S,v_T\rangle|&\le 2^{a-k},\\
f_S+f_T&\le 1+2^{a-k}.
\end{aligned}
```

The decoders are alternative experiments. They may share carriers.

Draw a uniform $`U`$ in the unit interval and take the binomial quantiles
at $`U`$ and $`1-U`$, giving counts $`s,t`$. For each interior quantile
the normalized count converges to $`1/2`$ plus the corresponding standard
normal quantile. The normal quantiles cancel, so

```math
s+t=n+k/2+o_{\mathbb P}(k).
```

Take a prefix of length $`s`$ and a suffix of length $`t`$ of the same
independent uniform ordering. Each marginal has the physical law, and
the overlap is the minimum $`(s+t-n)_+`$. With probability tending to
one it is at most $`3k/4`$. Use the sum inequality on that event and
the trivial bound two elsewhere. This gives $`F\le 1/2+o(1)`$.
The scalar sum constraints alone allow $`f_S=1/2`$ everywhere. The
vectors contain additional information.

## Constraints from many masks

The following [spectral estimate](https://github.com/GoGoKo699/Quantum-Erasure-Converse/blob/main/science/window.md)
applies to any family of masks indexed by a uniform cube of $`m`$ bits.
Let $`A`$ flip one uniformly chosen bit, $`J`$ complement all bits, and
$`v`$ be the function returning the corresponding $`v_S`$. Use uniform
probability in the function inner product. Suppose for all integers
$`j\ge0`$ that

```math
|\langle v,JA^j v\rangle|\le 2^{-b}D^j .
```

If $`D\gt1`$ is fixed, $`b\to\infty`$ and $`b/\sqrt m\to\eta\gt0`$,
the cube mean score $`Q`$ satisfies

```math
\begin{aligned}
\limsup Q&\le G\left(c_0\eta\left(\frac{2D}{D^2-1}\right)^{1/2}\right),\\
c_0&=\frac{4\ln 2}{\pi},\qquad G(y)=\frac1{1+\cosh y}.
\end{aligned}
```

The estimate separates the constant Walsh component from the other
degrees using an analytic function of $`A`$. Controlling its absolute
Taylor coefficients pays for the growth $`D^j`$ in the overlap bound.
The constant component has squared norm at least $`Q^2`$ because all
the masks use the same $`\psi`$. This is where one encoder matters.

We apply the estimate to three kinds of averages of the **original**
scores. Permutations and coin flips in these averages are proof devices.
No wiring information is supplied to either party.

### Two auxiliary count laws

Take $`w=1`$ or $`w=1/2`$. Randomly permute the slots and use $`wn`$
singletons and $`(1-w)n/2`$ pairs. A fair bit determines survival on each
singleton. A fair bit on each pair selects exactly one survivor. The
count is a shifted binomial,

```math
\frac{(1-w)n}{2}+\mathrm{Bin}(wn,1/2).
```

Thus the normalized count tends to $`\mathcal N(0,w)`$. Conditional
on the count the mask is uniform by permutation symmetry of this draw.

There are $`m=(1+w)n/2`$ bits. Antipodal masks are disjoint. After
$`j`$ extra flips a coordinate visited an odd number of times contributes
the same choice to both masks. Its mean factor in $`2^{|S\cap T|}`$
is $`3/2`$ on a singleton and two on a pair. Conditional on the walk
these factors multiply by independence of the starting bits. Charging
a factor on every visit only increases this bound. Averaging the
independent steps gives $`b=k`$ and $`D_w=(2+w)/(1+w)`$. Hence the
limsup of the score for each auxiliary law is bounded by

```math
U_w=G\left(c_0\left(\frac{4D_w}{(1+w)(D_w^2-1)}\right)^{1/2}\right).
```

These bounds are about 0.323663 and 0.318248 respectively. Neither is
a bound for the physical law by itself.

### A bound at each lower count

Write $`x_s=(2s-n)/k`$ and let $`m_n(x_s)`$ average the score over all
$`s`$-subsets. Freeze $`(2s-n)_+`$ survivors and $`(n-2s)_+`$ losses,
then pair all remaining sites and select one survivor per pair. A
uniform permutation again gives the desired uniform layer. Here

```math
m=\min(s,n-s),\quad b=k-(2s-n)_+,\quad D=2 .
```

The frozen survivors are common to both masks and explain the reduction
in $`b`$. Along any sequence $`x_s\to 1-u`$ with $`u\gt0`$, we have
$`m/n\to1/2`$ and $`b/k\to\min(1,u)`$. Thus

```math
\begin{aligned}
\limsup m_n(x_s)&\le C(u),\\
C(u)&=G\left(c_0\sqrt{8/3}\min(1,u)\right).
\end{aligned}
```

All cube estimates are uniform over the initial permutation, so averaging
over it preserves each conclusion. No symmetry of the encoder was used.

## Reflecting counts at the recovery threshold

Take a sequence approaching the optimal limsup. Extend $`m_n`$ to a
step function constant on cells of width $`2/k`$ centered at the grid
points, and zero beyond the grid. As $`0\le m_n\le1`$, pass to a further
weak-star convergent subsequence in $`L^\infty(\mathbb R)`$, with limit
$`M`$. Such subsequences exist by separability of $`L^1`$. This gives
convergence against any fixed integrable density.

The cell densities obtained by dividing the three count probabilities
by the mesh converge in $`L^1`$ to their Gaussian densities. On a compact
interval this follows from the binomial local central limit theorem
(or Stirling's formula uniformly in a bounded standardized window).
The tails are tight by the bounded second moments. All three laws use
the same lattice spacing, including the shifted binomial. It follows
that their score limits use the same $`M`$. With $`\phi_w`$ the centered
normal density of variance $`w`$ and $`\phi=\phi_1`$, these limits are

```math
\begin{aligned}
T&=\int_{\mathbb R} M(x)\phi(x-1/2)\,dx,\\
Q_w&=\int_{\mathbb R} M(x)\phi_w(x)\,dx\le U_w .
\end{aligned}
```

Here $`T=\limsup_r F_r^\star`$. The sequential bound on lower counts
implies $`M(1-u)\le C(u)`$ almost everywhere for $`u\gt0`$. Indeed,
on any compact subinterval of positive $`u`$ the positive excess over
the continuous cap vanishes uniformly, or a violating sequence would
have a convergent subsequence contradicting the bound. Test against
nonnegative functions there.

To relate opposite sides of $`x=1`$, take $`g=\lceil\sqrt k\rceil`$
and pair count $`s`$ with $`2h-g-s`$. In every bounded central window
the two counts are valid eventually, with minimum overlap $`k-g`$.
Using prefixes and suffixes with uniform marginals gives

```math
m_n(x_s)+m_n(2-2g/k-x_s)\le1+2^{-g}.
```

The slack matters. Taking $`g=0`$ would only bound the sum by two.
Reflection maps whole cells to cells up to endpoints. Integrate against
a nonnegative compactly supported continuous test function and change
variables in the second term. The shift of the reflected test by
$`2g/k`$ vanishes in $`L^1`$, while $`m_n`$ stays bounded. Therefore

```math
M(1-u)+M(1+u)\le1
```

almost everywhere. This step requires no continuity of the code's score
as the count changes.

## A signed comparison of three Gaussian laws

Subtract $`\alpha=3/10`$ times the fair score and $`\beta=1/5`$ times
the mixed score from the physical score. The resulting density is

```math
W(x)=\phi(x-1/2)-\alpha\phi(x)-\beta\phi_{1/2}(x).
```

For $`u\ge0`$, $`W(1+u)\gt0`$ since
$`\phi(u+1/2)\ge\phi(u+1)`$ and
$`\phi_{1/2}(u+1)\le\sqrt2\,\phi(u+1)`$.
Define the difference across the reflection by

```math
\begin{aligned}
L(u)&=\phi(u-1/2)-\phi(u+1/2),\\
L_w(u)&=\phi_w(u-1)-\phi_w(u+1),\\
G_0(u)&=L(u)-\alpha L_1(u)-\beta L_{1/2}(u).
\end{aligned}
```

For $`l=M(1-u)`$ replacing $`M(1+u)`$ by $`1-l`$ can only increase
the signed score. Relative to the threshold profile with scores zero
below one and one above, the change on this pair is now
$`[W(1-u)-W(1+u)]l=G_0(u)l`$. Its upper bound is
$`C(u)[G_0(u)]_+`$, where $`[y]_+=\max(y,0)`$.
Adding back the auxiliary scores using their ceilings yields

```math
\begin{aligned}
T_0={}&\Phi(-1/2)+\alpha[U_1-\Phi(-1)]\\
&+\beta[U_{1/2}-\Phi(-\sqrt2)],\\
T\le{}&T_0+\int_0^\infty [C(u)G_0(u)]_+\,du\\
\lt{}&0.410914 .
\end{aligned}
```

These two weights suffice. The argument makes no claim that they are
optimal or that a physical encoder attains the resulting bound.

## Certifying the decimal

The [interval calculation](../verification/window.py) needs no estimated
roots of $`G_0`$. For $`u\ge4`$,

```math
\frac{L(u)}{L_1(u)}
=\frac{\exp(3/8)}{2\cosh(u/2)}\lt\alpha .
```

Since $`L_{1/2}(u)\ge0`$, the positive part vanishes there. On each
of $`[0,1]`$ and $`[1,4]`$ extend the corresponding analytic formula
for $`H=C G_0`$ into complex discs of radius $`1/2`$ around points of
the interval. For the first piece the imaginary part of the argument
of $`\cosh`$ has magnitude at most $`c_0\sqrt{8/3}/2\lt\pi/2`$.
Thus the real part of $`\cosh`$ is nonnegative and $`|C|\le1`$.
On the second piece the cap is constant. The variance-one and
variance-half Gaussian terms have moduli bounded respectively by
$`e^{1/8}/\sqrt{2\pi}`$ and $`e^{1/4}/\sqrt\pi`$. Summing with the
absolute coefficients gives $`|H|\le2`$. Cauchy's derivative estimate
therefore gives $`|H''|\le16`$ on each piece.

Use mesh $`1/N`$ with $`N=4096`$, so the join at one is a node. Linear
interpolation of $`H`$ errs by at most $`16/(8N^2)=2/N^2`$ per point.
Taking the positive part is 1-Lipschitz and convex, so the line through
the endpoint positive parts bounds the positive part of the interpolant
from above. Integrating gives the trapezoid sum of endpoint positive
parts plus at most $`8/N^2`$. This controls all sign changes.

For each normal tail in $`T_0`$, subtract the integral from zero to its
positive cutoff from one half. The same radius and modulus bound give
$`|\phi^{(4)}|\le4!\,2\cdot2^4=768`$. Composite Simpson quadrature
with 512 equal subintervals on $`[0,a]`$ has error at most
$`768a(a/512)^4/180`$. Including both quadrature errors and enclosing
the evaluations by interval arithmetic gives $`T_0\lt0.405959462`$
and the full upper bound below $`0.410913614`$. This certifies the
strict ceiling while leaving a gap above the fixed-code benchmark.

[Return to the scientific account](README.md)
