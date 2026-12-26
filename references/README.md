[Project](../README.md) · [Science](../science/README.md) · [Bibliography](references.bib)

# What changes when the survival probability moves?

Three quantities answer different questions about loss. One can optimize the number of logical qubits at fixed error, the probability of an almost perfect flagged recovery, or the average overlap with a Bell target of fixed dimension. This work uses the third quantity, counting every outcome. The survival advantage is comparable to the fluctuations in the fraction received.

## Balanced and antidegradable erasures

[Castro-Landolt, Ahmed and Smith](https://arxiv.org/abs/2611.30902), Theorem 1, Proposition 8 and Theorem 9, give the fixed-survival asymptote $`\gamma+(1-\gamma)/d`$ for $`0\lt\gamma\le1/2`$ with a fixed logical dimension and physical qudits. They use fractional extendibility and a permutation-invariant code combining repeated basis states with single excitations. At half survival this gives the baseline here. Their displayed conditional score as a function of retained fraction $`x`$ and parameter $`t`$ is

```math
d^{-1}\big(\sqrt t+\sqrt{(d-1)(1-t)x}\big)^2.
```

When $`x`$ converges to one half, optimizing this formula still gives the balanced limit, by Cauchy–Schwarz. The [present construction](../science/routing.md) also uses vacuum and excitation components. It makes the effective share of the excitation respond to a count change of order $`\sqrt n`$ even though the change of fraction vanishes. The comparison with their score concerns the specified decoder.

Grouped binary excitations and paid labels also appear in the research records of [Vaquerizo Partal](https://www.alphaxiv.org/abs/2612.quantum-communication-severe-erasure) and [Börjesson Sesma](https://www.alphaxiv.org/abs/2612.excitation-stabilizer-codes-qubit-erasure). Those accounts concern resource costs or block lengths for growing messages. They are listed for context at the level of their public summaries. No theorem here relies on those summaries or on priority for the grouped encoding.

## Cloning and correction

[Hashagen](https://arxiv.org/abs/1607.03723) treats the tradeoff between the two outputs of a universal asymmetric cloner. We derive the needed weighted Bell bound directly. The eigenvalue and the two-output cloner are background. The [two-count theorem](../science/complementary-counts.md) realizes the joint amplitudes on random complementary subsets using a fixed encoder. For independent losses the posterior weights vary across the count window. The [strict comparison](../science/crossover.md#a-strict-comparison-at-positive-bias) explains why the proposed smooth code leaves a fourth-order gap.

[Alhejji et al.](https://arxiv.org/abs/2607.17319) bound recovery probabilities under high-accuracy requirements on successful recovery. Our two output scores can both be imperfect. Each loss pattern contributes its actual Bell fidelity, without a success flag. A bound on the probability of perfect recovery does not by itself evaluate this average.

## Coding rates and critical fluctuations

[Wilde](https://arxiv.org/abs/2611.32395) studies optimal logarithmic code sizes at fixed erasure probability and error. Appendix F, Proposition F.2 also gives the balanced two-projector bound. The fixed-probability expansion has a remainder on a scale that cannot resolve our constant-size message. Its fixed-parameter assumptions would also need a uniform justification before substituting a varying erasure probability.

The [binary projection proof](../science/rank.md) uses elementary subspace counts, a bivariate central limit theorem and repeated dimension truncation. Its purpose is to couple the leading fluctuations of several projected ranks to one survivor count. The [recovery proof](../science/routing.md) uses this coupling to activate several coherent groups on the same binary block. The comparison above identifies the role of these steps without claiming an exhaustive literature search.

## Related erasure models

- [Spatial burst losses](https://github.com/GoGoKo699/Quantum-Burst-Erasure-Exponents/blob/c827f22333296b9d7fbe4d66874c5f567b4392c8/science/theorem.md) use the equal-weight sum of complementary Bell scores in an error exponent. Here the conditional likelihood determines the weight of each score.
- [Predictive erasure memory](https://github.com/GoGoKo699/Predictive-Erasure-Memory/blob/92c576bd6e8e53c7001a84e7042483070ec0e67d/science/routing.md) uses weighted excitations with a preview and a single survivor. Here the sender sees no preview. A binary code changes the effective excitation share at decoding.
- [Reference-free erasure coding](https://github.com/GoGoKo699/Reference-Free-Erasure-Coding/blob/8319f38cc0e6a18e9b390dd3fec11fff932e5013/science/model.md) treats an unknown common rotation and growing messages. The present channel has a shared computational basis and a fixed message dimension.

## Further reading

[Watrous, *The Theory of Quantum Information*](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf), 2018 prepublication draft, provides the channel and fidelity conventions used in the [learning guide](../learning/README.md). The asymptotic erasure argument is developed here.

## A square-root number of logical qubits

[The growing-message experiment](../science/window.md) keeps the channel bias at the fluctuation scale and allows the Bell rank to grow. The one-code argument uses the standard stabilizer correction criterion, as developed in [Gottesman's thesis](https://arxiv.org/abs/quant-ph/9705052). A direct Pauli count gives a finite guarantee at this varying survival probability.

[Quantum Erasure Converse](https://github.com/GoGoKo699/Quantum-Erasure-Converse/blob/7ec79ebe56398c97db1b1e121c1df1d4540cda5c/science/window.md) proves the simultaneous comparison and the auxiliary bounds used here. Its [restricted converse](https://github.com/GoGoKo699/Quantum-Erasure-Converse/blob/7ec79ebe56398c97db1b1e121c1df1d4540cda5c/science/restricted.md) identifies classes that cannot improve the benchmark. The [fixed-loss result](https://github.com/GoGoKo699/Quantum-Erasure-Converse/blob/2bb261d5864c8c6a63234d9b6d5882a367d8f091/science/threshold.md) assumes a fixed gap from half loss. Here the conversion from several mask constraints to a physical Bell score uses reflected counts and a signed comparison of Gaussian densities.
