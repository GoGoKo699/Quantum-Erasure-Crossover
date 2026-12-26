[Project](../README.md) · [Learning guide](../learning/README.md) · [References](../references/README.md)

# From the cloning bound to one encoder

The lost systems can be treated as a second receiver for the purpose of a bound. Optimizing separately over each possible split gives the two sides more freedom than a real encoder has. The main result shows how much of that freedom can be realized with one encoding chosen before the loss.

| Step | Question | Where to look |
| --- | --- | --- |
| 1 | How much Bell fidelity can two disjoint receivers share? | [Task, projectors and Gaussian upper bound](crossover.md) |
| 2 | How does one switch attain the optimal split for two possible counts? | [Complementary counts](complementary-counts.md) |
| 3 | How can many switches act on a single superposition? | [Coherent routing and local decoder](routing.md) |
| 4 | Why do all the switches respond to the same random count? | [Projection lemma and its proof](rank.md) |
| 5 | How closely do the bounds agree? | [Quadratic gain and fourth-order gap](crossover.md#why-the-coefficients-match) |

## Reading the proof in dependency order

The Bell bound is independent of the construction. The projection lemma supplies nested subspaces with specified slopes. The routing proof uses their projected dimensions to choose one set of binary matrices, then gives an explicit decoder. The resulting profile is the only input from the construction needed for the Gaussian lower bound. The two-count theorem uses the local decoder with a single matrix and needs no nested rank approximation.

The distinction between a **rank** and a **count** is essential. An independent set of qubits for each switch would reveal a noisy subsample of the total count. In the nested construction the same bulk positions serve every layer. Each layer uses the dimension added when passing from one projected space to the next. These increments sum to the actual bulk survivor count.

## Notation and scope

- In the fixed-message theorem the input dimension is fixed. All physical carriers are qubits. The number of survivors includes the header, excitation groups and bulk.
- The score is squared fidelity with a pure Bell target. Positivity of the bias favors the larger set. The weights on a pair of complementary masks are conditional probabilities.
- The sender can choose a code for a known law. The decoder sees the positions and can solve binary systems determined by the mask. The complement enters the proof as a hypothetical decoder and never has to communicate.
- The approximations are in probability or mean over the stated losses. A guarantee for uniform positions at each central count still allows bad masks of that size.
- At a fixed approximation accuracy, the number of thresholds is finite. The binary construction takes a large-block limit before refining the profile. Finally the bias tends to zero. No polynomial convergence rate is assumed.

[Finite tests and their limits](../verification/README.md) · [Background and attribution](../references/README.md)

## A separate limit with a growing message

[The growing-message theorem](window.md) considers a logical dimension that grows exponentially in the square root of the carrier count. Start with the single-code benchmark and the cost of the header and excitation groups. The [simultaneous comparison](https://github.com/GoGoKo699/Quantum-Erasure-Converse/blob/main/science/window.md) adds constraints beyond two-receiver cloning. The final Gaussian calculation combines them to obtain a ceiling below 0.410914 for arbitrary encoders. The [restricted converse](https://github.com/GoGoKo699/Quantum-Erasure-Converse/blob/main/science/restricted.md) settles the stabilizer case.
