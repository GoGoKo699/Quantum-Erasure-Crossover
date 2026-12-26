[Project](../README.md) · [30 milestones](milestones.md) · [Proofs](../science/README.md)

# From a Bell test to a loss-dependent decoder

A source prepares a pair of entangled qubits. One stays in the lab. The other is encoded across many carriers. The receiving lab sees the empty positions and has to return one qubit on every run. How much does it help to receive a few more carriers than the environment?

Start by giving the receiver no information at all. If it outputs a fixed state, the reference is still maximally mixed. The Bell test then passes with probability $`1/4`$. Reliable transmission would give one. At balanced random loss the best limiting answer lies between these values at $`3/4`$. The first question is what happens just above this point. [A second question](#when-the-message-grows) asks what changes when the number of logical qubits grows with the block.

## A short route through the book

Use John Watrous, [*The Theory of Quantum Information*](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf), the 2018 prepublication draft. The section numbers below refer to that PDF. The book supplies the language for the experiment. The binary and asymptotic arguments are developed in the linked proofs.

| Read | Translate to this experiment | Apply |
| --- | --- | --- |
| §2.1.3, reductions and purifications | The reference is a separate register. Trace out the missing positions, keeping the mask as classical information. | [M01–M02](milestones.md) |
| §2.2.2, representations of channels | An instrument can record a label. Its Kraus operators must sum to a trace-preserving operation when labels are ignored. A coherent dilation can instead keep a control in superposition. | [M03 and M11](milestones.md) |
| §3.2.1, Proposition 3.13 | Square the book's fidelity with a pure target to get the probability of passing its projector test. Here the target is the normalized Bell vector. | [Scoring by Kraus traces](../science/routing.md#aligning-the-received-modes-and-scoring-the-channel) |
| §4.1.2, Example 4.12 | The two-dimensional Weyl operators give bit and phase flips. Keeping both controls coherent lets the receiver reverse a transfer. | [Local extraction](../science/routing.md#exact-local-extraction-on-a-good-cut) |

## Why compare two receivers?

Imagine keeping the lost qubits. Each side can run the decoder appropriate to its own positions. The state before the loss is common to both experiments, and operations on the two sides commute. If both sides always passed the Bell test, the same reference would be maximally entangled with two disjoint systems.

The quantitative version replaces this contradiction with the largest eigenvalue of a weighted sum of projectors. For a qubit the two Bell ranges overlap by $`1/2`$. Equal weights give $`(1+1/2)/2=3/4`$. A three-to-one weighting raises the ceiling to $`(4+\sqrt7)/8`$. Work through [M05–M10](milestones.md) to see how the odds of a particular mask and its complement supply the weights.

## A switch you can calculate by hand

In one color block encode the excitation as a uniform sum over positions. If a quarter of these positions survive, the received part has squared norm $`1/4`$ and amplitude $`1/2`$. The decoder can combine the surviving positions into one mode because it knows which positions survived. Measuring the occupied position would destroy its coherence with vacuum.

Now put 60% of the excitation weight in an unprotected group and 40% in a group that moves to the larger side when the imbalance is big enough. While both groups split nearly evenly, the receiver gets about half of the weight. Above the threshold the larger side gets

```math
0.6\times 0.5+0.4=0.7 .
```

The amplitude entering the Bell overlap is then $`\sqrt{0.7}`$. On the smaller side it is $`\sqrt{0.3}`$. No sender operation has to predict which side will be larger. See [M11–M17](milestones.md) and the [one-switch proof](../science/complementary-counts.md).

## Why the binary ranks matter

Each group needs a reliable answer to a question about the **same total** number of survivors. Giving each group its own sample leaves sampling noise comparable to the variation we want to measure. Instead, project nested binary spaces onto the surviving positions. The rank differences tell the receiver which coefficient strings can be extracted. The proof uses many mild dimension caps to make those differences track the total count.

[M18–M22](milestones.md) explain why the errors become smaller than the square root of the number of carriers. [M23–M26](milestones.md) combine this fact with the quantum decoder. At fixed logical dimension, the last calculation balances the benefit of favoring the more likely side against the cost of splitting unevenly. Optimizing that balance produces a gain proportional to the **square** of the small bias.

## Try the numerical check

Run [the verification script](../verification/README.md) and compare the two columns for dimension two. Subtract 0.75 from each fidelity and divide by the squared bias, as the script does. Each quotient approaches 1.5. Their agreement tests the calculation. The [large-block proof](../science/crossover.md) explains why the result applies when the number of carriers grows without bound.

## When the message grows

Take k = 2r logical qubits, n = k² carriers and survival probability 1/2 + 1/(4k). For k = 8 the sender has 64 carriers. The logical dimension is 256, so the earlier routing scheme would need 255 excitation colors even before paying for its label. One position per color already exceeds the budget. The fixed-dimension calculation cannot answer this question.

A different construction chooses a Clifford encoding in advance. The sender pads the input with zeroes and applies that same circuit for every mask. At k = 8 the expected survivor count is 34 and the threshold (n+k)/2 is 36. With 37 survivors, counting possible harmful Pauli errors gives a failure bound of 1/4 over random circuits for that mask. At 38 survivors it drops to 1/16. Average over the flags first, then choose one circuit at least as good as the average. The code choice costs no transmitted label. Failed recoveries still return a state and contribute to the Bell score.

In general the threshold is k/4 above the mean and the standard deviation is close to k/2. The limiting upper tail is Φ(−1/2), about 0.308538. Here Φ denotes the standard normal distribution function. The [random-coding proof](../science/window.md) shows why the shortfall near the threshold vanishes.

## Why the ceiling drops below one half

Match a low count with the opposite quantile of the count distribution. For example, if two counts are 32 and 36 out of 64, a prefix and a suffix of one random ordering share exactly four carriers. Each set separately is uniform at its count. Unlike complementary sets, the receivers share inputs, so we compare **alternative** tests. Watrous’s channel representation lets us write both probabilities on the same encoded state. Four shared qubits have dimension 16, compared with 256 for the target. The two scores then sum to at most 1 + 16/256.

At large k, opposite quantiles typically share about k/2 positions and this correction vanishes. The resulting scalar inequalities still permit every score to equal one half. The [simultaneous comparison in Quantum-Erasure-Converse](https://github.com/GoGoKo699/Quantum-Erasure-Converse/blob/main/science/window.md) keeps the vectors behind the scores. It limits their average over fair masks, over masks built from single sites and pairs, and at a single survivor count. All are tests of the same encoder.

[M27–M30](milestones.md) explain how to combine the constraints. The [weighting proof](../science/window.md) reflects counts around the coding threshold and bounds how much success below it can compensate for failure above it. The resulting upper limit is below **0.410914**. [Stabilizer codes](https://github.com/GoGoKo699/Quantum-Erasure-Converse/blob/main/science/restricted.md) attain the benchmark asymptotically and cannot improve on it by a constant. Whether an unrestricted encoder can do better remains open.
