# Quantum Erasure Crossover

How much does a small surplus of surviving qubits help when sending half of a Bell pair? If exactly half the carriers survive on average, the receiver and the environment have equal chances. The best limiting Bell fidelity is **75%**. Just above this point, a code can use **how many** extra carriers arrive to decide how much quantum information to recover.

Send one logical qubit through $`n`$ independently erased physical qubits. Each survives with probability $`p_n=1/2+c/\sqrt n`$. The receiver knows the surviving positions. The sender has no feedback, preshared entanglement or extra communication channel. The score is the probability of passing the original Bell test, averaged over all loss patterns.

## The sharp increase

Take large blocks at fixed $`c`$, then let $`c`$ decrease to zero from above. The upper and lower limits of the optimal score both obey

```math
F_\pm(c,2)=\frac34+\frac32 c^2+O(c^4).
```

| Information used by the code | Leading gain above 3/4 |
| --- | --- |
| A fixed balanced split | Zero |
| A different fixed score for each side of half | $`3c^2/\pi`$ |
| A split that varies with the survivor count | $`3c^2/2`$ |

The middle row is optimal under the [two-score restriction](science/crossover.md#what-the-magnitude-contributes). The last row meets an upper bound for arbitrary encoders and decoders to leading order. For fixed logical dimension $`d\ge2`$ the baseline is $`(1+1/d)/2`$ and the coefficient is $`d-1/d`$. At fixed $`c\le0`$ the baseline itself is the limit.

## How a fixed encoder adapts to losses

1. **Spread a single excitation.** An input-dependent label selects which basis vector becomes vacuum. The other basis vectors become orthogonal excitations spread across groups. The repeated label travels through the same losses.
2. **Give each group a different recovery threshold.** With an almost even split, each side retains the part of that group it received. Beyond the group's threshold the larger side recovers it in full. Nested binary spaces let all thresholds respond to the same survival count.
3. **Combine the surviving modes coherently.** The receiver knows which linear equations can be solved from the flags. It recovers the available groups and aligns their amplitudes while preserving phase relative to vacuum.

Every transmitted register fits within the $`n`$ qubits. The construction proves existence and can require very large blocks. It gives no practical block length or gate advantage. For fixed positive $`c`$ the explicit code and converse differ. The exact optimal curve remains open.

A simpler case has just two possible survivor counts, equally far above and below half. When the margin grows but is sublinear, one switch attains the [exact asymptotic asymmetric cloning bound](science/complementary-counts.md). For a qubit with a 75% chance of receiving the larger share, the optimum is about **83.07%**.

## What if the message also grows?

Send $`k=\sqrt n`$ logical qubits with $`k`$ even and survival probability $`1/2+1/(4k)`$. The excitation construction would require more carriers than are available, even before protecting its label.

Our [growing-message analysis](science/window.md) gives a one-encoder benchmark of **0.308538** to six decimals. Opposite survivor counts give an asymptotic ceiling of one half. With [Quantum Erasure Converse](https://github.com/GoGoKo699/Quantum-Erasure-Converse/blob/main/science/window.md), we reduce the ceiling to **strictly below 0.410914**. The companion proof compares many Bell tests on the same state. Here we weight those comparisons by survivor count and [certify the numerical bound](verification/README.md#the-growing-message-bound).

The [benchmark is optimal for stabilizer encoders](https://github.com/GoGoKo699/Quantum-Erasure-Converse/blob/main/science/restricted.md). Whether arbitrary encoders can outperform it by a constant remains open.

## Reading and verification

- [Scientific account](science/README.md) · [Main theorem and bounds](science/crossover.md) · [Decoder](science/routing.md) · [Binary rank proof](science/rank.md)
- [Learning guide](learning/README.md) · [30 milestones](learning/milestones.md) · [Research context](references/README.md)
- [Numerical checks](verification/README.md) · [Retrieval guide](llms.txt)

Run the finite checks from the repository root with Python 3 and NumPy.

```sh
python3 verification/verify.py
```

They test the Bell bound, small-bias coefficient, coherent recovery on a finite cut and exact binary subspace counts. The asymptotic result depends on the proofs.

## Purpose

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
