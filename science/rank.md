[Start](../README.md) · [Coherent routing](routing.md)

# Nested binary projections with prescribed slopes

The routing construction needs several dimensions to fluctuate with the **same** survivor count. Taking a fraction $`a`$ of the coordinates would give the desired slope, but under fair sampling the variance left after subtracting $`a`$ times the total count would be $`Na(1-a)/4`$ for an integral block size $`Na`$. We reduce this variance by repeatedly taking direct sums and imposing a dimension cap far out in the upper tail.

## Projection lemma

Fix an integer $`M\ge 1`$ and real numbers $`1=a_0\gt a_1\gt\cdots\gt a_M=0`$. For all sufficiently large $`N`$ there are deterministic binary linear spaces

```math
\mathbb F_2^N=C_0\supsetneq C_1\supsetneq\cdots
\supsetneq C_M=\{0\}.
```

For a mask $`S\subseteq [N]`$, write $`K=|S|`$ and let $`P_S`$ keep the coordinates in $`S`$. Define

```math
\begin{aligned}
R_i(S)&=\dim P_S C_i,\qquad b_i=\mathbb E_{1/2}R_i(S),\\
e_i(S)&=\frac{2}{\sqrt N}
\big[R_i(S)-b_i-a_i(K-N/2)\big],\\
H(S)&=\max_{0\le i\le M}|e_i(S)|.
\end{aligned}
```

Here $`\mathbb E_p`$ uses independent inclusion with probability $`p`$. The intercepts $`b_i=b_i(N)`$ are always computed at fair inclusion. We have $`b_0=N/2`$, $`b_M=0`$ and

```math
\min_{1\le i\le M}\frac{b_{i-1}-b_i}{\sqrt N}
\to \infty .
```

The same nested spaces have the following two properties for every fixed $`A\ge 0`$.

**Local product laws.** Uniformly in $`|p-1/2|\le A/\sqrt N`$,

```math
\mathbb E_p\big[H(S)^2+H(S^c)^2\big]\to 0 .
```

**Fixed counts.** Let $`S_k`$ be the first $`k`$ positions of a uniform random permutation of $`[N]`$. Then

```math
\mathbb E\max_{|k-N/2|\le A\sqrt N}
\big[H(S_k)^2+H(S_k^c)^2\big]\to 0 ,
```

where a maximum over an empty set is zero. Thus the estimate holds even simultaneously along this random chain of masks. Each $`S_k`$ is uniform given its size. There is no assertion for every individual mask of a given size.

In particular, at each layer the dimension seen after quotienting by the next space is $`R_{i-1}(S)-R_i(S)`$. Its fluctuation about $`b_{i-1}-b_i`$ equals

```math
(a_{i-1}-a_i)(K-N/2)+o_{\mathbb P}(\sqrt N).
```

This is the positive slope used to place a threshold in [coherent routing](routing.md).

## One finite block

All masks in the construction are fair. On a block of length $`B`$, let $`C`$ be a nonzero binary space of dimension $`d_C`$, $`R=\dim P_S C`$, and $`K=|S|`$. Use the centered variables

```math
\begin{aligned}
X&=\frac{2(R-\mathbb E R)}{\sqrt B},
&Y&=\frac{2(K-B/2)}{\sqrt B},\\
a&=\mathbb E[XY],
&v&=\mathbb E X^2 .
\end{aligned}
```

The count variable $`Y`$ has variance one, so $`a`$ is the least squares slope and the residual variance is

```math
D=\mathbb E (X-aY)^2=v-a^2 .
```

The full space starts at $`(a,v,D)=(1,1,0)`$. For every nonzero space, $`0\lt\mathbb E R\lt d_C`$ and $`v\gt 0`$ by considering the empty and full masks.

Adding one coordinate changes the rank by zero or one. We use the following elementary bounded differences estimate throughout. For any function of the fair bits changing by at most $`2/\sqrt B`$ per bit, reveal the bits successively and track the conditional expectation. Each increment, given the past, takes two opposite values of magnitude at most $`1/\sqrt B`$ with equal probability. Thus its conditional variance is at most $`1/B`$ and its conditional exponential moment at argument $`t`$ is at most $`\exp(t^2/(2B))`$ since $`\cosh u\le e^{u^2/2}`$. Summing the variances and iterating the moment bound gives

```math
\mathrm{Var}(X)\le 1,\qquad
\mathbb E e^{tX}\le e^{t^2/2}.
```

The same estimates apply to every centered function with that difference bound. In particular they apply to $`Y`$ and to the residuals $`e_i`$ at length $`N`$, since a bit addition changes $`R_i-a_iK`$ by either $`-a_i`$ or $`1-a_i`$.

Direct sums over $`m`$ disjoint copies replace $`(X,Y)`$ by the sum of $`m`$ independent copies divided by $`\sqrt m`$. This preserves $`a,v,D`$ exactly. If a nested family has already been built, we repeat the entire family in this way before adjoining a new space below its last nonzero member.

## Cost of a binary dimension cap

Let $`U`$ have dimension $`d`$ over $`\mathbb F_2`$ and $`T`$ be a fixed linear map of rank $`r`$ on $`U`$. Take a uniformly random $`h`$-dimensional subspace $`V\subseteq U`$. For

```math
\delta=\min(h,r)-\dim T(V)
```

we claim $`\mathbb E_V(2^\delta-1)\le 1`$. When $`h\le r`$, count nonzero vectors in $`V\cap\ker T`$. Every nonzero vector of $`U`$ lies in $`V`$ with probability $`(2^h-1)/(2^d-1)`$, so for $`d\ge 1`$

```math
\mathbb E_V(2^\delta-1)
=\frac{(2^{d-r}-1)(2^h-1)}{2^d-1}
\le 2^{h-r}.
```

When $`h\ge r`$, the deficit is the dimension of $`V^\perp\cap\mathrm{im}\,T^*`$ in the dual space. Indeed these are the linear forms pulled back from $`T(U)`$ that vanish on $`V`$. The annihilator $`V^\perp`$ is uniform of dimension $`d-h`$, so the same count gives

```math
\mathbb E_V(2^\delta-1)
=\frac{(2^r-1)(2^{d-h}-1)}{2^d-1}
\le 2^{r-h}.
```

The zero space is immediate. For integer $`\delta\ge 0`$, $`\delta^2=\delta+2\binom{\delta}{2}\le 2(2^\delta-1)`$. Averaging first over subspaces and then over fair masks with $`T=P_S|_U`$ gives a **single deterministic** $`V`$ for which $`\mathbb E_S\delta^2\le 2`$.

Exact attainment of the cap with high probability would be false in general. For the projection onto the first $`h`$ of $`2h`$ coordinates, generate a uniform $`h`$-space by taking the span of $`h`$ independent uniform vectors conditioned on linear independence. Linear independence after projection implies linear independence before projection. The probability of zero deficit is therefore

```math
\frac{\prod_{j=1}^{h}(1-2^{-j})}
{\prod_{j=h+1}^{2h}(1-2^{-j})}
\to \prod_{j=1}^{\infty}(1-2^{-j})\le \tfrac12 .
```

The bounded second moment suffices because the rank is measured in units of the square root of block length.

## Effect of one cap on the slope and error

Fix $`L\gt 0`$ and put $`g=\Phi(L)`$, $`q=1-g`$, where $`\Phi`$ is the standard normal distribution function. Starting with the finite block above, take $`m`$ copies. Set $`\mu=\mathbb E R`$, $`\sigma^2=\mathrm{Var}(R)=Bv/4`$ and choose $`h_m`$ to be a nearest integer to

```math
m\mu+L\sigma\sqrt m .
```

For all sufficiently large $`m`$, $`0\lt h_m\lt m d_C`$. Apply the deterministic choice just proved to $`U=C^{\oplus m}`$ with this dimension. The rank of the new space is

```math
R'_m=\min\left(h_m,\sum_{\ell=1}^m R_\ell\right)-\delta_m,
\qquad \mathbb E\delta_m^2\le 2 .
```

Let $`U_m=\sum_\ell X_\ell/\sqrt{mv}`$ and $`Y_m=\sum_\ell Y_\ell/\sqrt m`$. Write $`f(x)=\min(x,L)`$. Centering and rescaling at length $`mB`$ now gives

```math
\begin{aligned}
X'_m&=\frac{2(R'_m-\mathbb E R'_m)}{\sqrt{mB}}\\
&=\sqrt v\big[f(U_m)-\mathbb E f(U_m)\big]+\eta_m,\\
\|\eta_m\|_2&\le\frac{2(\sqrt 2+1/2)}{\sqrt{mB}} .
\end{aligned}
```

The two terms in the bound come from the deficit and integer rounding. Centering cannot increase an $`L^2`$ norm.

By the bivariate central limit theorem $`(U_m,Y_m)`$ converges to a possibly singular centered Gaussian pair $`(G,Z)`$ with unit variances and covariance $`a/\sqrt v`$. Second moments of the clipped variables and their mixed moments converge as well. In fact the normalized sums have uniformly bounded fourth moments for this fixed block by the exponential moment bound, and $`|f(x)|\le |x|`$. This gives uniform integrability of the squares and products. The term $`\eta_m`$ vanishes in mean square.

Gaussian regression gives $`\mathbb E[Z\mid G]=(a/\sqrt v)G`$. Integration by parts against the standard normal density gives $`\mathbb E[Gf(G)]=\mathbb E f'(G)=g`$. Consequently the parameters of the new space satisfy, as $`m\to\infty`$ at fixed block and $`L`$,

```math
\begin{aligned}
a'_m&=ga+o(1),\\
v'_m&=v\,\mathrm{Var}(f(G))+o(1),\\
D'_m&=g^2D+v\big[\mathrm{Var}(f(G))-g^2\big]+o(1).
\end{aligned}
```

The bracket is the minimum mean square error of predicting $`f(G)`$ by an affine function of $`G`$. It is positive for every finite $`L`$ because $`f`$ has two different slopes on sets of positive Gaussian measure. Thus a single fixed cap on repeated full spaces would leave a nonvanishing normalized error even at the correct limiting slope. Using $`G`$ itself as predictor bounds the bracket above by $`\mathbb E(G-L)_+^2`$. For $`t\ge 0`$ the standard normal density satisfies $`\phi(x+t)\le e^{-Lt}\phi(x)`$ for $`x\ge L`$. Integrating first in $`x`$ and then in $`t`$ gives

```math
\begin{aligned}
\mathbb P(G\gt L+t)&\le q e^{-Lt},\\
\mathbb E(G-L)_+^2
&=2\int_0^\infty t\,\mathbb P(G\gt L+t)\,dt\\
&\le 2q/L^2 .
\end{aligned}
```

This factor of $`q`$ allows many small changes in slope while keeping the total error small.

## Selecting the nested spaces

Take $`L`$ large enough that $`q\lt\min_i(a_{i-1}-a_i)`$, with the minimum over $`1\le i\le M`$. For each interior target let $`j_i`$ be the first nonnegative integer with $`g^{j_i}\le a_i`$. These indices are finite, positive and strictly increasing, since consecutive powers differ by at most $`q`$. We have $`0\le a_i-g^{j_i}\le q`$.

Start from the full space of length one. Perform the cap construction up to the last selected index, with no steps if there is no interior target. At each step choose a finite repetition number large enough to make the absolute errors in the formulas for the new slope and $`D`$ at most $`q/L^2`$ each, and the new dimension strictly between zero and the previous dimension after repetition. This is possible sequentially since the current block is fixed when choosing the next repetition number. Denote the actual parameters after step $`j`$ by $`\widehat a_j,D_j`$. Using $`v\le 1`$,

```math
\begin{aligned}
|\widehat a_j-g^j|
&\le g|\widehat a_{j-1}-g^{j-1}|+q/L^2,\\
D_j&\le g^2D_{j-1}+3q/L^2.
\end{aligned}
```

Both errors start at zero. Summing the geometric series gives $`|\widehat a_j-g^j|\le 1/L^2`$ and $`D_j\le 3/L^2`$ at every step. Later direct sums preserve these parameters for every earlier member. Retain the full space and the selected members, then append the zero space.

Write $`B_L`$ for the final block length and $`X_i`$ for the centered, normalized rank of retained member $`i`$. For an interior member, orthogonality of the least squares residual to $`Y`$ gives a bound at its prescribed slope.

```math
\begin{aligned}
\mathbb E(X_i-a_iY)^2
&=D_{j_i}+(\widehat a_{j_i}-a_i)^2\\
&\le \frac{3}{L^2}+\left(q+\frac1{L^2}\right)^2
=\rho_L .
\end{aligned}
```

This defines $`\rho_L`$ even when there are no interior members. The endpoint errors vanish. Each inclusion is strict. The gap in expected rank across any inclusion is positive since rank differences are nonnegative and strictly positive on the full mask, which has probability $`2^{-B_L}`$. Denote the smallest such mean gap by $`\gamma_L\gt 0`$. No uniform lower bound on $`\gamma_L`$ is needed.

## Passing to every large length

For each sufficiently large integer $`L`$, fix one block just constructed. At length $`N=sB_L+r`$ with $`0\le r\lt B_L`$, take $`s`$ copies and use the leftover coordinates only in $`C_0`$. All ranks are centered at their own fair means. Independence of copies and of the leftover count gives, for $`i\ge 1`$,

```math
\begin{aligned}
\mathbb E_{1/2} e_i(S)^2
&\le \frac{sB_L}{N}\rho_L+\frac{r}{N}a_i^2,\\
b_{i-1}-b_i&\ge s\gamma_L .
\end{aligned}
```

Choose a strictly increasing sequence of integer cutoffs $`N_L`$ so large that for every $`N\ge N_L`$,

```math
N\ge 2B_L,\qquad
\frac{B_L}{N}\le\frac1L,\qquad
\frac{\gamma_L\sqrt N}{2B_L}\ge L .
```

Use the largest $`L`$ with $`N_L\le N`$. Then $`s\ge N/(2B_L)`$, hence every mean gap is at least $`L\sqrt N`$. Also $`L\to\infty`$ and

```math
\mathbb E_{1/2}H(S)^2\le M(\rho_L+1/L)\to 0 .
```

This order of choices allows very large finite blocks and makes no efficiency claim.

## Changing the mask law

**Product laws.** The fair exponential moment estimate gives $`\mathbb P_{1/2}(|e_i|\gt x)\le 2e^{-x^2/2}`$ for $`x\ge 0`$. Since $`M`$ is fixed, the sixth moment of $`H`$ is uniformly bounded. Cauchy–Schwarz thus gives

```math
\mathbb E_{1/2} H^4
\le \big(\mathbb E_{1/2} H^2\,\mathbb E_{1/2} H^6\big)^{1/2}
\to 0 .
```

For the likelihood ratio $`W_p`$ relative to the fair law, independence gives

```math
\mathbb E_{1/2} W_p^2
=\big(1+4(p-1/2)^2\big)^N\le e^{4A^2}.
```

Hence $`\mathbb E_p H^2\le e^{2A^2}(\mathbb E_{1/2}H^4)^{1/2}`$ uniformly in the stated range. Complementation replaces $`p`$ by $`1-p`$ in the same range.

**Fixed counts.** Given a permutation, adding or deleting one position changes $`H(S_k)`$ by at most $`2/\sqrt N`$. Independently draw $`J\sim\mathrm{Bin}(N,1/2)`$, so $`S_J`$ has the fair product law. For every fixed $`\tau\gt 0`$ there is a constant $`c_{A,\tau}\gt 0`$ such that, for all large $`N`$ and all $`|k-N/2|\le A\sqrt N`$,

```math
\mathbb P(|J-k|\le\tau\sqrt N)\ge c_{A,\tau}.
```

Indeed, along any sequence of central counts one can pass to a subsequence with $`2(k-N/2)/\sqrt N\to x\in[-2A,2A]`$. The binomial central limit theorem gives limiting mass $`\Phi(x+2\tau)-\Phi(x-2\tau)`$, whose minimum on this compact interval is positive.

On this event $`H(S_k)\le H(S_J)+2\tau`$. Squaring and averaging over $`J`$ conditional on the permutation gives the pointwise bound

```math
H(S_k)^2\le 8\tau^2+
\frac{2}{c_{A,\tau}}\mathbb E_J H(S_J)^2 .
```

Its right side is independent of $`k`$. Take the maximum first and then average over permutations. The same inequality holds along the complementary chain, since a one-position change has the same bound and $`S_J^c`$ is also fair. The limsup for the maximum of the sum is at most $`16\tau^2`$. Sending $`\tau`$ to zero proves the fixed-count assertion and completes the lemma.
