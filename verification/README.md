[Start](../README.md) · [Python source](verify.py)

# Finite checks of the erasure argument

From the repository root, run the deterministic checks with Python 3 and NumPy.

```sh
python3 verification/verify.py
```

A failed comparison raises an exception. The script uses absolute error for scalars, the Euclidean norm for vectors and the Frobenius norm for matrices. The default tolerance is $`2\times10^{-12}`$. The coefficient test below has a separate tolerance. The binary counts use exact integers.

## Two receivers and the small-bias coefficient

For $`d=2,3`$, build the normalized Bell projector on the reference and receiver A, tensor it with the identity on B, then interchange A and B to get the second projector. Diagonalization of the weighted sum must give

```math
\frac{1+\sqrt{1-4p(1-p)(1-d^{-2})}}{2}.
```

Here $`p`$ weights receiver A in a complementary pair. To score the code, start with a Bell input and retain a branch register $`j`$. Within branch $`j`$, input $`x=j`$ contributes amplitude $`V/d`$ on output $`(j,j)`$. For $`x\ne j`$, put amplitudes $`a/d,b/d`$ on $`(x,j),(j,x)`$. Check that the reference remains maximally mixed. Contracting the state with each projector must give $`[V+(d-1)a]^2/d^2`$ and the same expression with $`b`$. For shell weights 0.5, 0.57, 0.75, 0.99 and 1, the normalized cloning amplitudes with $`V=a+b`$ must attain the top eigenvalue.

For the excitation profile use $`V=\sqrt{2d/(d+1)}`$ and split the remaining mode amplitude according to

```math
u(z)=\tfrac12[1+\tanh(2(d+1)cz)].
```

Set $`(a,b)=\sqrt{d/(d+1)}(\sqrt{u},\sqrt{1-u})`$. Pair the two densities at $`z`$ and $`-z`$ under $`N(2c,1)`$. Their sum weights the integral, and the positive density divided by that sum gives $`p`$. This obtains the weights directly from probabilities. The script uses 80 Gauss–Legendre nodes on $`[0,10]`$ and checks the integrated mass.

For each average $`F`$, the predicted coefficient is $`(d^2-1)/d`$. Compute

```math
Q(c)=\frac{F(c)-(1+1/d)/2}{c^2}.
```

The table gives the raw quotients. The script requires $`[4Q(0.001)-Q(0.002)]/3`$ to match the prediction within $`2\times10^{-7}`$, cancelling the leading even correction.

| Dimension | Bias | Excitation | Bell bound |
| ---: | ---: | ---: | ---: |
| 2 | 0.002 | 1.499881528 | 1.499922011 |
| 2 | 0.001 | 1.499970377 | 1.499980501 |
| 3 | 0.002 | 2.666240204 | 2.666368102 |
| 3 | 0.001 | 2.666560013 | 2.666592007 |

## Coherence across a single cut

Use two Bell inputs with both data qubits on the low side. The first has visible Pauli key $`s`$ and the second hidden key $`r`$. The two keys and the independent filler $`u`$ are two-bit strings. The encoder superposes all 64 triples with equal amplitude and applies $`X^x Z^z`$ for key $`(z,x)`$. Write $`T(z,x)=(z,x\oplus z)`$. The transmitted coordinates on the two sides are

```math
\begin{aligned}
H&=(s\oplus r,r\oplus u,u),\\
L&=(s,v),\qquad v=s\oplus u\oplus T(r).
\end{aligned}
```

After undoing the visible Pauli from $`L`$, trace out $`H`$. The predicted state is the first Bell pair tensored with $`I_{64}/64`$ on the second reference, its data qubit and the low coordinates. This checks correlations with the entire low output.

The high decoder inverts its six-bit map, changes the filler to $`v`$, applies a Hadamard to the phase bit of $`r`$ and uses that bit to flip the bit-shift register. The script checks unitarity and compares all final amplitudes to two recovered Bell pairs, one extra Bell pair across the cut, and matching registers $`(s,v)`$ in uniform superposition. A sample run gave reduced-state error $`2.78\times10^{-17}`$ and amplitude error zero.

## Rank deficit

Enumerate all 67 binary subspaces of dimension $`k=0,\ldots,4`$ in four coordinates, counting each distinct span once. For projection onto the first $`r`$ coordinates, let $`\delta`$ be the smaller of $`k,r`$ minus the projected dimension. Count nonzero vectors of the subspace in the projection kernel. Each fixed nonzero vector belongs to a uniform subspace with probability $`(2^k-1)/15`$. Dividing the expected kernel size by $`2^{\max(k-r,0)}`$ gives the following exact test after subtracting one.

```math
\mathbb E(2^\delta-1)
=\frac{(2^{\min(k,r)}-1)(2^{4-\max(k,r)}-1)}{15}.
```

For all 25 dimension pairs the script checks this identity, $`\mathbb E(2^\delta-1)\le 1`$, and $`\mathbb E\delta^2\le 2`$. These finite calculations leave the simultaneous nested construction, limiting arguments and asymptotic error estimates to the proofs.

## The growing-message bound

Run [the interval certificate](window.py) separately with Python 3 and mpmath 1.3.0.

```sh
python3 -m pip install mpmath==1.3.0
python3 verification/window.py
```

The [error analysis](../science/window.md#certifying-the-decimal) splits the integrand at one, proves that the positive part vanishes beyond four and bounds the interpolation error even across unknown sign changes. The script evaluates interval enclosures with 32 decimal digits and adds the deterministic error allowances. The endpoint of the certified upper interval must be below 0.410914. The observed enclosure is inside (0.4109136134, 0.4109136137).

The two intermediate bounds, about 0.323663 and 0.318248, concern auxiliary laws. The final calculation uses both on the same profile. Its integral bounds the physical score and leaves the unrestricted optimum open.
