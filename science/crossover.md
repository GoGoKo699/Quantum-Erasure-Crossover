[Start](../README.md) · [Routing construction](routing.md) · [Complementary counts](complementary-counts.md)

# How entanglement transmission rises above one half survival

An encoder must commit before it sees a loss pattern. With half of the carriers left on average, the lost carriers would make an equally good receiver. A slight bias makes these two receivers distinguishable by the number of qubits they get. How much of this information can a single encoding exploit?

## Task and main result

Fix an integer $`d\ge 2`$. The sender holds one half of the unit vector

```math
|\Phi_d\rangle=d^{-1/2}\sum_{x=1}^d |x\rangle_R|x\rangle .
```

An arbitrary channel encodes the second system into $`n`$ labelled qubits. Each survives independently with probability $`p_n=1/2+c/\sqrt n`$ for all sufficiently large $`n`$. The receiver gets those in $`S`$ and knows their positions. Each mask specifies a channel from the survivors to a single $`d`$-level output. Neither party acts on $`R`$. There is no preshared entanglement, feedback, side channel or postselection. The parties can agree on the code using the law, including $`c`$, and use arbitrary local operations and work space. No assumption of permutation symmetry on the code is needed.

The score is the expected **squared** Bell fidelity $`\langle\Phi_d|\rho_{R,\mathrm{out}}|\Phi_d\rangle`$, including failures. Let $`F_n^*(c,d)`$ be its supremum. Define

```math
\begin{aligned}
F_- &= \liminf_{n\to\infty} F_n^*(c,d),\\
F_+ &= \limsup_{n\to\infty} F_n^*(c,d),\\
F_0 &= (1+1/d)/2,\qquad D_d=(d^2-1)/d .
\end{aligned}
```

**Theorem.** For each fixed $`c\le 0`$ both envelopes equal $`F_0`$. For $`c\downarrow0`$ from the right they satisfy

```math
F_\pm(c,d)= F_0 + D_d c^2 + O_d(c^4).
```

In particular, the right-hand coefficient is $`3/2`$ for one logical qubit. The two limits are ordered. The theorem gives neither a uniform error estimate for a simultaneous scaling of $`c`$ and $`n`$, nor a proof that the envelopes agree at every fixed positive $`c`$. A fidelity at fixed logical dimension does not specify a communication rate.

## A bound for every encoder

The argument works for any input-independent mask law $`\mu`$. For a given mask, run the decoder on $`S`$ and the decoder for the complementary event on $`S^c`$ in parallel on a single encoded input. The marginalized scores coincide with the separate scores, since a trace-preserving operation on one side leaves the other marginal unchanged. The two outputs and the common reference thus form one state.

Let $`P,Q`$ test the Bell state between the reference and outputs one and two respectively, tensored with identity on the unused output. In register order $`R,1,2`$, define

```math
\begin{aligned}
u_j&=d^{-1/2}\sum_x |x,x,j\rangle,\\
v_j&=d^{-1/2}\sum_x |x,j,x\rangle.
\end{aligned}
```

These are orthonormal bases of the respective ranges, with $`\langle u_i,v_j\rangle=\delta_{ij}/d`$. The two-dimensional spans for distinct labels are mutually orthogonal. On each span, $`pP+(1-p)Q`$ has trace one and determinant $`p(1-p)(1-d^{-2})`$. It vanishes on the remaining space. Its largest eigenvalue is

```math
\lambda(t)=\frac{1+\sqrt{d^{-2}+(1-d^{-2})t^2}}2,
\qquad t=2p-1.
```

For the unordered pair of masks take $`p=\mu(S)/[\mu(S)+\mu(S^c)]`$, skipping pairs of zero mass. This bounds their conditional average. The function is even, so averaging over individual masks simply gives

```math
F_n^*\le\mathbb E_\mu\lambda\!\left(
\frac{\mu(S)-\mu(S^c)}{\mu(S)+\mu(S^c)}
\right).
```

This is the [asymmetric cloning bound](../references/README.md). Maximizing independently on each pair relaxes the requirement of a single encoder. The construction below addresses that requirement.

## The Gaussian bounds

Write $`K=|S|`$ and $`Z_n=(2K-n)/\sqrt n`$. The binomial central limit theorem gives $`Z_n\Rightarrow Z`$ with $`Z\sim\mathcal N(2c,1)`$. For independent losses the signed weight difference is

```math
\begin{aligned}
t_n&=\tanh\!\left[(K-n/2)\log\frac{p_n}{1-p_n}\right]\\
&=\tanh\!\left[(2c+O_c(n^{-1}))Z_n\right].
\end{aligned}
```

The logarithm is natural. Bounded convergence in distribution gives $`F_+\le U_d(c)=\mathbb E\lambda(\tanh(2cZ))`$.

For the lower bound choose the filter and received excitation weight

```math
\begin{aligned}
A&=\sqrt{2d/(d+1)},\qquad B=\sqrt{d/(d+1)},\\
u(z)&=\tfrac12[1+\tanh(2(d+1)cz)],\\
g(u)&=d^{-2}[A+(d-1)B\sqrt u]^2 .
\end{aligned}
```

For $`c\ge0`$ the function $`u`$ is continuous, nondecreasing and satisfies $`u(-z)=1-u(z)`$. The [routing lemma](routing.md) realizes this profile in the large-block limit, giving

```math
L_d(c)=\mathbb E g(u(Z))\le F_-\le F_+\le U_d(c).
```

In the routing proof the composite function $`g(u(z))`$ is denoted by $`g(z)`$. Every finite approximation uses the same encoder for all masks. Different layers of the excitation become recoverable at different absolute count imbalances. To coordinate their transitions, the [binary projection lemma](rank.md) makes all their accessible dimensions follow the *same* random count.

For $`c\le0`$, a receiver at fair survival can reproduce the lower survival by independent thinning, so the balanced upper bound applies. The unwrapped excitation alone with the displayed filter and $`u=1/2`$ attains $`F_0`$ in the limit for any fixed $`c`$. This proves the nonpositive assertion.

## Why the coefficients match

Pair $`z`$ and $`-z`$ in the Gaussian law. At magnitude $`z\ge0`$, the difference between the conditional probabilities of the two signs is $`t=\tanh(2cz)`$, by the ratio of the normal densities. Let $`r=u(z)-1/2`$. The paired performance is

```math
H(t,r)=\frac{1+t}{2}g(1/2+r)
       +\frac{1-t}{2}g(1/2-r).
```

Writing $`a=(d-1)/d`$ and $`b=(d-1)/[d(d+1)]`$, direct expansion gives

```math
\begin{aligned}
H(t,r)&=F_0+a t r-b r^2+O_d(r^4+|t r^3|),\\
\lambda(t)&=F_0+\tfrac14 D_d t^2+O_d(t^4).
\end{aligned}
```

The gain comes from assigning a larger share to the more likely side. Even at equal odds, asymmetry costs a quadratic amount. Completing the square gives

```math
a t r-b r^2=\tfrac14 D_d t^2
 - b\big[r-(d+1)t/2\big]^2 .
```

With $`x=2cz`$ the proposed profile has $`r=\tfrac12\tanh((d+1)x)=(d+1)t/2+O_d(x^3)`$. Both paired expressions equal $`F_0+D_d x^2/4+O_d(x^4)`$. The error estimate is global in $`x`$ after enlarging its constant. Taylor's theorem applies in a fixed interval about zero, and outside it bounded scores and the quadratic term are dominated by a constant times $`x^4`$. Using $`\mathbb E Z^2=1+4c^2`$ and bounded fourth moment near zero proves the theorem.

## A strict comparison at positive bias

The explicit lower bound and the pairwise upper bound differ for every $`c\gt0`$. On a pair with $`z\gt0`$ the lower score is the Bell score of the joint branch vector with relative amplitudes $`A`$ for matching input and label and $`B\sqrt u,B\sqrt{1-u}`$ for the other inputs. To lie in the span of the two Bell ranges, the coefficient at $`|j,j,j\rangle`$ must equal the sum of the two off-label coefficients. This follows directly from the displayed bases $`u_j,v_j`$ by looking at $`|x,x,j\rangle`$ and $`|x,j,x\rangle`$ for $`x\ne j`$. Thus saturation would require

```math
A=B(\sqrt u+\sqrt{1-u}).
```

But $`A/B=\sqrt2`$, whereas $`u(z)\gt1/2`$ makes the right-hand ratio strictly smaller. The comparison concerns this particular code. The optimum over other encoders is still between the bounds.

One more order gives the size of this uncertainty. With $`\kappa=(d+1)/2`$ the proposed split satisfies $`r=\kappa t+O_d(t^3)`$. Taylor expansion of the square root in the paired score gives

```math
\begin{aligned}
H(t,r)={}&F_0+a tr-b r^2\\
&+btr^3-\tfrac54 b r^4+O_d(t^6).
\end{aligned}
```

The residual square from completing the quadratic is of order six. Subtracting the expansion from the Bell eigenvalue therefore gives

```math
\lambda(t)-H(t,r)
=\frac{(d-1)(d+1)^3}{64d}t^4+O_d(t^6).
```

As before, the remainder can be bounded globally in $`x=2cz`$. Since $`\mathbb E Z^4=3+O(c^2)`$ and sixth moments stay bounded,

```math
U_d(c)-L_d(c)
=\tfrac34 D_d(d+1)^2 c^4+O_d(c^6).
```

This is the width of the proven interval. It does not fix the fourth-order coefficient of the optimum.

## What the magnitude contributes

Suppose the *conditional scores* average to one constant on positive counts and another on negative counts, up to vanishing mean error at fixed $`c\gt0`$. To use the paired inequality for these constants, require the approximation in mean absolute error over masks, with the sign determined by $`Z_n`$. The reflected law is contiguous to the original law for fixed $`c`$. Indeed the second moment of its likelihood ratio equals

```math
\left(1+\frac{(2p_n-1)^2}{p_n(1-p_n)}\right)^n=O_c(1).
```

Thus the two constants also describe a random complementary pair conditioned on a positive count, up to vanishing error. Apply the Bell bound to each such pair with the **same** weight $`p=\Phi(2c)`$, where $`\Phi`$ is the standard normal distribution function. The tie mass vanishes and the actual majority probability converges to this weight. The best limiting score under this restriction is

```math
\begin{aligned}
\lambda(2\Phi(2c)-1)
&=F_0+\frac{2}{\pi}D_d c^2+O_d(c^4).
\end{aligned}
```

[The two-count construction](complementary-counts.md) attains it. This comparison is about a restriction on the resulting scores. It does not bound all decoders that happen to make a binary decision internally. The factor $`2/\pi`$ is the square of the mean absolute value of a standard normal, whose second moment is one. Varying the split with the size of the majority recovers the missing contribution.

[Next, examine the case with only two survivor counts.](complementary-counts.md)
