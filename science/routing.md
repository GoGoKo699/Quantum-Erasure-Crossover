[Start](../README.md) · [Rank lemma](rank.md) · [Crossover](crossover.md)

# Coherent routing through binary erasures

A layer carries part of a single excitation. Near an even cut, each side keeps
the qubits of that layer it actually gets. Beyond a chosen imbalance, the
larger side can recover the **entire** layer, including its phase relative to
vacuum and to every other layer. The switch is made by local decoding. The
encoder uses one fixed state preparation for all cuts.

## Finite-profile lemma

Let $`d\ge 2`$ be fixed. A mask $`S`$ of surviving positions among $`n`$
qubits is independent of the input and uniform given $`K=|S|`$. Its positions
are known at the receiver. Write $`Z_n=(2K-n)/\sqrt n`$. Choose constants

```math
\begin{aligned}
&A,B\gt 0,\qquad A^2+(d-1)B^2=d,\\
&t_1\gt t_2\gt\cdots\gt t_M\gt 0,\\
&w_i\ge 0,\qquad w_0=1-\sum_{i=1}^M w_i\ge 0.
\end{aligned}
```

Define the received weight and Bell fidelity profile by

```math
\begin{aligned}
u(z)&=\frac12+\frac{\mathrm{sgn}(z)}2
       \sum_{1\le i\le M,\,t_i\lt |z|} w_i,\\
g(z)&=\frac{[A+(d-1)B\sqrt{u(z)}]^2}{d^2}.
\end{aligned}
```

There are unassisted encoders and decoders with conditional entanglement
fidelity $`F_n(S)`$ satisfying

```math
\mathbb E\big[|F_n(S)-g(Z_n)|\mid K=k\big]=o(1)
```

uniformly for standardized counts in any fixed compact set disjoint from
$`\{\pm t_i\}_{i=1}^M`$. Here the fidelity is the overlap with the normalized
input Bell projector after transmission of one half. If $`Z_n\Rightarrow Z`$
and the limit has no atoms at the thresholds, the unconditional fidelity
converges to $`\mathbb E g(Z)`$. The choice of step value at a jump is
immaterial to that statement. With $`M=0`$ only the unwrapped group is needed.

## The filter and its physical registers

Take $`r=\lfloor n^{1/4}\rfloor`$ and $`\ell=\lceil\log_2 d\rceil`$.
Allocate $`r`$ qubits for each of the $`\ell`$ header bits. Each group
$`i=0,\ldots,M`$ contains one block of $`r`$ qubits for each of
$`d-1`$ colors. Write $`q_i=(d-1)r`$ for its size and $`P_i`$ for its
register. Group zero is unwrapped. The remaining bulk has size

```math
N=n-r[\ell+(M+1)(d-1)]=n-o(\sqrt n).
```

Let $`|\Omega\rangle`$ denote the vacuum of all the groups. Write
$`|e_{i,h}\rangle`$ for the normalized uniform superposition of one excitation
in block $`(i,h)`$ and zeros elsewhere, and put

```math
|W_h\rangle=\sum_{i=0}^M\sqrt{w_i}\,|e_{i,h}\rangle.
```

For each label $`j\in\{1,\ldots,d\}`$, fix a bijection $`h_j`$ from the
basis indices other than $`j`$ to the colors. Use the instrument with Kraus
operators

```math
E_j=\frac1{\sqrt d}\left(
 A|\Omega\rangle\langle j|
 + B\sum_{x\ne j}|W_{h_j(x)}\rangle\langle x|
 \right).
```

Orthogonality gives $`\sum_j E_j^\dagger E_j=I`$ by the constraint on
$`A,B`$. The label is the actual instrument outcome, whose probability can
depend on the input. Encode $`j-1`$ in binary, repeating each bit in the
header. Apply the bulk isometry below to the groups. Every header, group
and bulk qubit goes through the same erasures. The header is the receiver's
only source of the label.

## One set of matrices for all counts

Suppose $`M\ge 1`$. Set $`z_i=-t_i`$, so the $`z_i`$ increase. Use the
[Rank lemma](rank.md) with any strictly decreasing slopes
$`1=a_0\gt a_1\gt\cdots\gt a_M=0`$. It gives nested spaces

```math
\mathbb F_2^N=C_0\supset C_1\supset\cdots\supset C_M=0.
```

For a bulk subset $`T`$ let $`\pi_T`$ denote coordinate projection. Define

```math
\begin{aligned}
R_i(T)&=\dim\pi_T C_i,\quad
 b_i=\mathbb E_{1/2} R_i,\\
\Delta_i(T)&=R_{i-1}(T)-R_i(T),\\
s_i&=a_{i-1}-a_i,\quad y(T)=\frac{2|T|-N}{\sqrt N}.
\end{aligned}
```

The expectation uses independent fair retention. Draw $`m_i`$ independent
uniform columns in $`C_{i-1}`$ to make $`G_i`$, with

```math
m_i=\mathrm{round}\big(b_{i-1}-b_i+s_i z_i\sqrt N/2\big).
```

Use nearest-integer rounding. The fair mean gaps divided by
$`\sqrt N`$ diverge. Thus $`m_i`$ exceeds $`2q_i`$ eventually. Reserve
$`2q_i`$ columns for Pauli controls and the rest for filler. The projected
columns, taken modulo $`\pi_T C_i`$, are independent uniform draws in the
quotient $`\pi_T C_{i-1}/\pi_T C_i`$ of dimension $`\Delta_i(T)`$.

For a uniformly drawn permutation of the bulk, let $`T`$ range over its
prefixes. Uniformly in a fixed central window containing all the $`z_i`$ in
its interior, the rank approximation gives

```math
\Delta_i(T)-m_i =
   s_i\big(y(T)-z_i\big)\sqrt N/2+o_{\mathbb P}(\sqrt N).
```

Choose a deterministic $`\epsilon_N\downarrow0`$ slowly enough that the
absolute errors for all these prefixes and layers are at most
$`(\min_i s_i)\epsilon_N\sqrt N/4`$ with probability tending to one, and
$`\epsilon_N\sqrt N/(1+\max_i q_i)\to\infty`$. Consider two tests.

* **Open.** At the smallest size with $`y(T)\ge z_i+\epsilon_N`$, require
  all $`m_i`$ projected columns to be linearly independent in the quotient.
* **Hidden.** At the largest size with $`y(T)\le z_i-\epsilon_N`$, require
  the filler columns alone to span the quotient.

On the rank event the first dimension exceeds $`m_i`$ by a diverging
margin. The second falls below $`m_i-2q_i`$ by a diverging margin.
For $`m`$ independent uniform columns in dimension $`D`$, dependence has
probability at most $`2^{m-D}`$ by summing over nonzero relations.
Failure to span has probability at most $`2^{D-m}`$ by summing over
nonzero linear functionals. Hence the probability of any failed test is
$`o(1)`$ jointly over the matrices and permutation. Include the reversed
permutation in the same union bound to cover complements.

Fix deterministic matrices by averaging this failure probability over the
matrices. Independence persists on enlarging a subset, since a relation
on the larger projection restricts to one on the smaller. Spanning persists
on shrinking a subset by projection. Thus with probability $`1-o(1)`$ over
the permutation, every prefix and its complement pass every test applicable
at their size, even beyond the central window. This selection also makes
$`G=[G_1\ \cdots\ G_M]`$ injective for all sufficiently large $`n`$.
Indeed some permutation passes, so at the full set all layers are open.
The first nonzero layer of a relation would give a nonzero relation modulo
the next space, which contains every later column.

## The bulk state

All binary additions below are in $`\mathbb F_2`$. In layer $`i`$, split
the coefficient string into $`r_i=(x_i,z'_i)`$, two strings of length
$`q_i`$, and filler $`v_i`$ of length $`m_i-2q_i`$. Denote the concatenation
of all coefficients by $`a`$, of length $`m=\sum_i m_i`$. For any joint
payload $`|\psi\rangle`$, including any reference, prepare

```math
V|\psi\rangle=2^{-m/2}\sum_a
 |Ga\rangle_{\mathrm{bulk}}
 \left(\bigotimes_{i=1}^M X^{x_i} Z^{z'_i}\right)|\psi\rangle.
```

Each Pauli acts bitwise on its group, with identity on everything else.
Injectivity makes this an isometry. One implementation starts with $`m`$
plus states inside the $`N`$ bulk qubits and zeros on the rest. Apply the
controlled Paulis, then a reversible binary change of basis extending the
columns of $`G`$. Indeed

```math
m=N/2+(\sqrt N/2)\sum_i s_i z_i+O(M).
```

The controls and filler are already counted in $`N`$. They are neither
measured nor recorded in a discarded register. For $`M=0`$ simply fill
the unused bulk with zeros.

## Exact local extraction on a good cut

Name the side with more bulk qubits $`H`$ and the other $`L`$, breaking
ties deterministically. Use these letters also for their bulk subsets.
Both are determined by the flags. Suppose both sides pass the applicable
tests and neither standardized bulk count lies within $`\epsilon_N`$ of
a threshold $`z_i`$. For large $`N`$, all layers are open on $`H`$.
On $`L`$ an initial segment is open and the remaining suffix is hidden.

The next operations on the two sides can be analyzed jointly. They are
local, so tracing out one side gives the same other output whether or not
the discarded side runs its operations.

1. **Separate the open layers.** On each side, solve for the coefficients of
   the first open layer modulo the next projected space, subtract those
   columns, and continue through its open prefix. All later columns lie in
   the space factored out at that step. Each solve is a linear inverse on
   the image, extendible linearly to the whole space. Copy its value into
   fresh local zeros by XOR and subtract reversibly, without reading the
   value. The high side ends with all coefficients and zero residual.
   The low side has its open prefix and the projected suffix. Both sides
   undo the open-prefix Paulis on their respective group qubits using the
   prefix common to both. Those coefficients now factor off as a fixed
   shared superposition. Each qubit open on both sides is restored where
   it landed.

2. **Remove dependence of the low bulk on hidden controls.** Write the low
   residual as $`Jr'+Cv`$, where $`r'`$ and $`v`$ collect just the hidden
   controls and filler. If the first hidden index is $`i`$, the hidden
   filler spans $`\pi_L C_{i-1}`$. To see this, start at the final layer
   with $`C_M=0`$ and lift one quotient at a time using the spanning tests.
   In particular $`CD=J`$ has a binary solution. On $`H`$ perform
   $`v\mapsto v+Dr'`$ reversibly. Reindexing the uniform sum by the new
   filler $`v'`$ makes the low residual $`Cv'`$. The normalized sum of
   $`|v'\rangle_H|Cv'\rangle_L`$ factors off, even if $`C`$ has a kernel.
   The high side computed $`D`$ from the mask and code alone.

3. **Move the hidden subsystem to the high side.** Let $`q`$ be its total
   number of qubits. For a computational basis input $`|b\rangle`$ on this
   subsystem, suppressing fixed factors, the state is

   ```math
   2^{-q}\sum_{x,z}(-1)^{z\cdot b}
        |x,z\rangle_H |b+x\rangle_{P}.
   ```

   Here $`P`$ denotes the original hidden qubits, wherever they landed.
   Apply Hadamards to the $`z`$ register on $`H`$, then XOR its new value
   into $`x`$. This gives

   ```math
   |b\rangle_{H_z}\otimes
     2^{-q/2}\sum_y |y\rangle_{H_x}|y\rangle_P .
   ```

   The second factor is independent of $`b`$. Linearity proves exact
   recovery for arbitrary superpositions entangled with other layers,
   vacuum, or an external reference. An empty suffix needs no operation.

Consequently a layer $`i`$ is split according to the physical cut when
$`|y(S_{\mathrm{bulk}})|\lt t_i`$. It is wholly assigned to the larger side
when $`|y(S_{\mathrm{bulk}})|\gt t_i`$. The original hidden qubits can all be
discarded. The low side retains no information about their input in the
discarded registers, even jointly with its residual bulk.

**Why phase control matters.** Dropping the phase controls and retaining only uniform
bit flips need not decouple even one hidden qubit. If that qubit lands on
the low side, the low channel on it is
$`\rho\mapsto(\rho+X\rho X)/2`$. It preserves the two orthogonal
$`X`$ eigenstates. On half of a Bell pair the joint state of this qubit
and the reference is an equal mixture of two orthogonal Bell states, at
trace distance $`1/2`$ from $`I/4`$. Counting the solved columns alone
would miss this failure.

## Aligning the received modes and scoring the channel

Let $`\alpha_{i,h}`$ be the surviving fraction of block $`(i,h)`$.
Write $`y=y(S_{\mathrm{bulk}})`$. After extraction the squared weight on the
receiver for color $`h`$ is

```math
\begin{aligned}
u_h&=w_0\alpha_{0,h}+\sum_{i=1}^M w_i f_{i,h},\\
f_{i,h}&=\begin{cases}
1 & y\gt t_i,\\
\alpha_{i,h}& |y|\lt t_i,\\
0 & y\lt -t_i.
\end{cases}
\end{aligned}
```

Up to the fixed factors, the vacuum is joint vacuum. Each $`|W_h\rangle`$
is the sum of a received one-excitation mode times lost vacuum and received
vacuum times a lost one-excitation mode, with amplitudes $`\sqrt{u_h}`$ and
$`\sqrt{1-u_h}`$. Nonzero normalized modes on each side are orthogonal
across colors. They are known from the positions and the code.

Read the surviving header qubits in the computational basis and require a
consistent bit value at every position of the binary label.
With a readable header, map the received vacuum to $`|j\rangle`$ and each
present normalized mode of color $`h_j(x)`$ to $`|x\rangle`$ by one
isometry on their span. This preserves their relative phases. Projecting
onto that span and replacing its orthogonal complement by a fixed state
extends the map to a channel. Absent modes need no normalization. On an
unreadable or invalid header, a failed required test, or a cut in a
threshold margin, output a fixed state. These rules give a local CPTP
decoder on every mask, with no need to act on a lost system.

For label $`j`$ the vacuum on the lost side gives the diagonal Kraus operator

```math
\frac{1}{\sqrt d}\left(A|j\rangle\langle j|
  + B\sum_{x\ne j}\sqrt{u_{h_j(x)}}\,|x\rangle\langle x|\right).
```

Lost excitations give multiples of $`|j\rangle\langle x|`$ with $`x\ne j`$
and zero trace. For Kraus operators $`D_a`$ the normalized Bell overlap is
$`d^{-2}\sum_a|\mathrm{Tr}\,D_a|^2`$, by contraction against the Bell
vector. Summing over all $`d`$ labels therefore gives exactly

```math
F_n(S)=\frac{[A+B\sum_{h=1}^{d-1}\sqrt{u_h}]^2}{d^2}.
```

## Passing to the count law

Condition on $`K=k`$ with $`|Z_n|\le R`$ for fixed $`R`$. The standardized
bulk count differs from $`Z_n`$ by at most $`2(n-N)/\sqrt n=o(1)`$ for
every mask. Conditional also on the number of bulk survivors, their
positions are uniform, so the matrix guarantees apply with failure probability
$`o(1)`$ uniformly in that size. On a compact set away from the jumps the
margin tests eventually classify every layer by $`Z_n`$.

Each repeated bit is missed with probability at most $`(1-k/n)^r`$ by
sampling without replacement. Each $`\alpha_{i,h}`$ has hypergeometric
mean $`k/n`$ and variance at most $`1/(4r)`$. Thus the probability of
any unreadable bit or any block fraction differing from $`k/n`$ by more
than $`r^{-1/4}`$ is at most

```math
\ell(1-k/n)^r+\frac{(M+1)(d-1)}{4\sqrt r}=o(1).
```

No independence between these tests is needed. On their joint success
and a good bulk cut,

```math
\max_h |u_h-u(Z_n)|\le r^{-1/4}+R/(2\sqrt n).
```

The square root is uniformly continuous even at zero. Both scores are
bounded by one, so these estimates prove the asserted conditional error.
Under weak convergence, first discard tails and small neighborhoods of
the finitely many thresholds, whose limiting total probability can be made
arbitrarily small. The bounded function $`g`$ is continuous almost surely
under the limit law. This proves convergence of the average fidelity.

For independent survival $`p_n=1/2+c/\sqrt n`$, conditioning on the count
indeed gives a uniform mask. The centered sum of the bounded Bernoulli
variables, scaled by $`2/\sqrt n`$, has variance $`4p_n(1-p_n)\to1`$
and satisfies the Lindeberg condition. Its standardized count has mean
$`2c`$, hence $`Z_n\Rightarrow Z\sim\mathcal N(2c,1)`$. Every finite grid
is admissible.

## Refinement

Let $`u_*`$ be any continuous nondecreasing function into $`[0,1]`$
satisfying $`u_*(-z)=1-u_*(z)`$. On $`t\ge0`$, the cumulative mass
$`v(t)=2u_*(t)-1`$ increases from zero to a limit at most one.
Choose $`T`$ so that the remaining increase is below $`\eta`$. Partition
$`[0,T]`$ into intervals on each of which $`v`$ increases by at most
$`\eta`$. Place that increase at the right endpoint, order the positive
thresholds decreasingly, and leave mass $`1-v(T)`$ unwrapped. The step
profile differs uniformly from $`u_*`$ by at most $`\eta/2`$, including
at the jumps. For a limit law with atoms the positive endpoints can be
chosen to avoid atoms of $`|Z|`$ by continuity and countability.

The Bell profiles thus converge uniformly. Take the large-block limit at
each fixed grid, then refine. This gives the corresponding lower bound on
the limit inferior of the optimal fidelity. A single sequence attaining
the target average can also use successively finer grids, delaying each
switch until its mean error and its fraction of $`\sqrt n`$ spent outside
the bulk are both below the desired tolerance for all larger sizes. This
is an existence argument with no bound on computational cost or useful
finite block lengths. The [Crossover](crossover.md) calculation selects
the smooth profile for the Gaussian law.
