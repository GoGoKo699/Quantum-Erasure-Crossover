[Start](../README.md) · [Bell bound](crossover.md) · [Local recovery](routing.md)

# When the size of the imbalance is known

For even $`n`$, suppose the number of survivors is $`n/2+w_n`$ with probability $`p\in[1/2,1]`$ and $`n/2-w_n`$ otherwise. All sets of a given size are equally likely. The integer margin satisfies $`w_n\to\infty`$ and $`w_n=o(n)`$. The sender knows the law but sees neither the sign nor the positions. Use the same unassisted fixed-message task and Bell score as in the [main theorem](crossover.md).

**Two-count theorem.** The optimal score tends to

```math
\lambda(2p-1)=\frac{1+\sqrt{1-4p(1-p)(1-d^{-2})}}{2}.
```

For a qubit at $`p=3/4`$ the value is $`(4+\sqrt7)/8`$, about 0.83072. Sending the entire message through a majority threshold and replacing a failure by a constant state gives $`p+(1-p)/d^2=0.8125`$. The balanced score is 0.75. A random mixture of these two strategies cannot account for the gain.

## Which amplitudes are optimal?

Complementary sets have equal binomial multiplicities. The [two-projector bound](crossover.md) therefore uses the same weights at every pair. For a maximizing vector $`a u_j + b v_j`$, take $`a\ge b\ge0`$ and normalize by $`a^2+b^2+2ab/d=1`$. With $`\lambda=\lambda(2p-1)`$, the eigenvalue equations are

```math
\lambda a=p(a+b/d),\qquad
\lambda b=(1-p)(b+a/d).
```

The ratio $`s=b/a`$ is the root in $`[0,1]`$ of $`ps^2+d(2p-1)s-(1-p)=0`$. The desired joint Kraus operators, in order of larger then smaller side, are

```math
K_j|x\rangle=\frac{a|x,j\rangle+b|j,x\rangle}{\sqrt d}.
```

Indeed the Bell input leads in branch $`j`$ to $`(a u_j+b v_j)/\sqrt d`$. Their squared norms sum to one and $`\sum_j K_j^\dagger K_j=I`$ by direct expansion. This is the standard asymmetric cloner. The issue is to distribute its amplitudes **before** the two sides are identified.

## A single switch

Use the instrument from [coherent routing](routing.md), with

```math
A=a+b,\quad B=\sqrt{a^2+b^2},\quad
w_0=\frac{2b^2}{B^2},\quad w_1=1-w_0.
```

The normalization of $`a,b`$ gives $`A^2+(d-1)B^2=d`$. For label $`j`$, the basis input $`j`$ becomes vacuum. Every other input becomes a coherent sum of an unwrapped excitation and a protected excitation of its color. Their amplitudes, before the common factor $`1/\sqrt d`$, are $`\sqrt2 b`$ and $`\sqrt{a^2-b^2}`$.

Here the only threshold is **zero**. A direct binary matrix suffices even if $`w_n/\sqrt n`$ vanishes or diverges. Choose $`r=\lfloor\sqrt{w_n}\rfloor`$ copies per header bit and sites per color in each group. This costs $`O_d(r)=o(w_n)`$ carriers, leaving $`N`$ bulk positions. Choose $`m=\lfloor N/2\rfloor`$ independent uniform binary columns of length $`N`$. Use $`2q`$ as controls for the $`q=(d-1)r`$ protected qubits and the remaining columns as filler.

On either count the larger and smaller bulk sizes $`h,l`$ satisfy

```math
h-m\ge w_n-O_d(r),\qquad
m-2q-l\ge w_n-O_d(r).
```

For a fixed mask the probability over matrices of dependent columns on the larger side or nonspanning filler on the smaller side is at most $`2^{m-h}+2^{l-m+2q}`$. Average over masks to fix one matrix with vanishing failure. A good mask implies injectivity on the full bulk. The [explicit local decoder](routing.md) transfers the protected group to the larger side while preserving coherence with the unwrapped group.

Each side receives a fraction tending in probability to one half of each unwrapped color, by the hypergeometric variance bound. Both get readable headers with probability tending to one. After local alignment the smaller amplitude tends to $`b`$ and the larger to

```math
\sqrt{b^2+(a^2-b^2)}=a.
```

These are norms of vectors in orthogonal physical modes. Coherent alignment sends their normalized superposition to one output basis state and preserves its phase relative to vacuum. For fixed $`d`$ the joint branch amplitudes converge to those of $`K_j`$, giving the upper bound in the limit. Each decoder acts locally. The actual receiver needs no access to the other side.

## Applying one switch to independent losses

For the independent model with $`c\ge0`$, set $`p=\Phi(2c)`$ and take $`r=\lfloor n^{1/4}\rfloor`$. With probability tending to one the absolute margin exceeds $`n^{1/3}`$ and the surviving fraction tends to one half by the Gaussian limit. The same rank and concentration estimates apply. They also work at odd lengths using the rounded bulk midpoint. The two conditional scores approach constants determined by the sign, and the larger set occurs with limiting probability $`p`$. This proves the [sign-only benchmark](crossover.md#what-the-magnitude-contributes).

The cloning eigenvector varies with the imbalance for independent losses. A single choice of $`a,b`$ cannot saturate the pointwise bound for every magnitude. The multiple switches in the main theorem optimize the first nonzero term without assuming such saturation.
