[Learning guide](README.md) · [Proofs](../science/README.md) · [References](../references/README.md) · [Checks](../verification/README.md)

# Thirty milestones in the erasure problem

The first ten milestones develop the tools for a bound that applies to every encoder. The remaining twenty follow the construction. They take twice the space because two arguments must meet on the same erasure pattern. Binary ranks decide which information each side can extract. Quantum operations must preserve the phases of that information.

The textbook references use John Watrous, [*The Theory of Quantum Information*][watrous] (2018, prepublication draft). Section numbers locate the definitions and tools. The linked project sections develop their application to erasures. Dependencies list earlier milestones used directly.

## Phase 1 · Background and preliminaries

### M01 · What counts as successful transmission?

**Target.** Normalize the $`d`$-dimensional Bell vector and trace out either half to obtain $`I/d`$. Derive scores of one for perfect recovery and $`1/d^2`$ for a fixed replacement state.

**Role.** These checks distinguish the Bell projector expectation used throughout from its square root.

**Dependencies.** None. [Task and score](../science/crossover.md#task-and-main-result) · [Watrous §§2.1.3 and 3.2.1, Proposition 3.13][watrous]

### M02 · What does a flagged loss leave behind?

**Target.** For survivors $`S`$, trace out the carriers in $`S^c`$ while keeping the reference. Record $`S`$ classically and average conditional scores with the mask probabilities.

**Role.** Each decoder may depend on the mask. The encoded state before the trace must be common to all masks.

**Dependencies.** M01. [Transmission model](../science/crossover.md#task-and-main-result) · [Watrous §2.1.3][watrous]

### M03 · How does a channel contribute to the Bell score?

**Target.** For Kraus operators $`D_j`$, use $`\sum_j D_j^\dagger D_j=I`$ and contract each branch against the Bell vector to obtain $`d^{-2}\sum_j|\mathrm{Tr}\,D_j|^2`$.

**Role.** The formula accounts for every branch, even when its probability depends on the input. It will score the encoder’s classical label without postselection.

**Dependencies.** M01, M02. [Channel score](../science/routing.md#aligning-the-received-modes-and-scoring-the-channel) · [Watrous §2.2.2][watrous]

### M04 · Why use two control bits to hide a qubit?

**Target.** Average conjugation by $`X^x Z^z`$ over both uniform bits to obtain $`I/2`$ for every qubit state. Omit the phase bit and check that both $`X`$ eigenstates survive unchanged.

**Role.** This detects a failure that a computational basis test would miss. Later the encoder keeps both controls coherent.

**Dependencies.** M03. [Phase-control counterexample](../science/routing.md#exact-local-extraction-on-a-good-cut) · [Watrous §4.1.2, Example 4.12][watrous]

### M05 · Can two mutually exclusive loss events be tested together?

**Target.** Apply the decoders for $`S`$ and $`S^c`$ to disjoint parts of one encoded state. Show that tracing out either output gives the other event’s reference and output state.

**Role.** Two fidelity requirements now constrain one three-party state. Trace preservation makes the joint test legitimate.

**Dependencies.** M02, M03. [Parallel decoding](../science/crossover.md#a-bound-for-every-encoder) · [Watrous §§2.1.3 and 2.2.2][watrous]

### M06 · How well can both outputs agree with the reference?

**Target.** Construct the Bell projector bases $`u_j,v_j`$ and compute $`\langle u_i,v_j\rangle=\delta_{ij}/d`$. For weights $`p,1-p`$ put $`t=2p-1`$ and derive the largest eigenvalue

$`\lambda(t)=[1+\sqrt{d^{-2}+(1-d^{-2})t^2}]/2.`$

**Role.** The endpoints give one. Equal weights give the balanced value $`F_0=(1+1/d)/2`$.

**Dependencies.** M05. [Two-dimensional eigenspaces](../science/crossover.md#a-bound-for-every-encoder) · [Numerical spectrum](../verification/README.md#two-receivers-and-the-small-bias-coefficient)

### M07 · Is a maximizing vector compatible with an untouched reference?

**Target.** Normalize $`a u_j+b v_j`$ using $`a^2+b^2+2ab/d=1`$. Derive the eigenvector equations and verify that the associated operators $`K_j`$ together form a trace-preserving channel.

**Role.** The asymmetric cloner supplies an attainable target for one pair of receiver weights. Its amplitudes specify what a distributed encoding must reproduce.

**Dependencies.** M03, M06. [Cloning amplitudes](../science/complementary-counts.md#which-amplitudes-are-optimal) · [Cloning background](../references/README.md#cloning-and-correction)

### M08 · How are pairs weighted under an arbitrary mask law?

**Target.** Group complementary masks under a law $`\mu`$. In each positive-mass pair use $`p=\mu(S)/[\mu(S)+\mu(S^c)]`$. Use the evenness of $`\lambda`$ to count each pair with its total mass.

**Role.** The bound allows a different maximizing state for each pair. Realizing the average with a common encoder remains a separate problem.

**Dependencies.** M05, M06, M07. [Averaging the bound](../science/crossover.md#a-bound-for-every-encoder)

### M09 · How much evidence does the survivor count carry?

**Target.** For independent survival $`p_n=1/2+c/\sqrt n`$, let $`K=|S|`$ and $`Z_n=(2K-n)/\sqrt n`$. Derive the log odds $`(2K-n)\log[p_n/(1-p_n)]`$ of a mask against its complement. The signed weight difference is the hyperbolic tangent of half these log odds.

**Role.** Masks are uniform conditional on the count. The evidence for the more likely side depends on the size of its majority.

**Dependencies.** M02, M08. [Count statistic](../science/crossover.md#the-gaussian-bounds)

### M10 · What universal bound survives at large block length?

**Target.** Obtain $`Z_n\Rightarrow Z\sim\mathcal N(2c,1)`$. Pass the bounded pair score to the limit $`U_d(c)=\mathbb E\lambda(\tanh(2cZ))`$. Use independent thinning to bound the score by $`F_0`$ for $`c\le0`$.

**Role.** This completes the converse. At positive bias the problem is to turn a range of count imbalances into different shares of one quantum message.

**Dependencies.** M06, M08, M09. [Gaussian bound and thinning](../science/crossover.md#the-gaussian-bounds) · [Count limit](../science/routing.md#passing-to-the-count-law)

## Phase 2 · Narrative and innovation

### M11 · How can one excitation carry a logical system?

**Target.** For label $`j`$, send basis state $`j`$ to vacuum and each other basis state to an orthogonal excitation mode. Verify that factors $`A/\sqrt d,B/\sqrt d`$ define an instrument when $`A^2+(d-1)B^2=d`$. Include repeated label bits in the carrier count.

**Role.** The encoder fixes a common vacuum and modes whose received amplitudes can change with the cut.

**Dependencies.** M03, M07. [Instrument and registers](../science/routing.md#the-filter-and-its-physical-registers)

### M12 · Can the balanced score be reached without a switch?

**Target.** Spread each color uniformly across a growing block. Show that each received fraction tends to $`1/2`$ and the header is readable with high probability. Use $`A=\sqrt{2d/(d+1)}`$ and $`B=\sqrt{d/(d+1)}`$ to recover $`F_0`$.

**Role.** This solves the nonpositive side of the problem and supplies a baseline for measuring the gain at positive bias.

**Dependencies.** M03, M10, M11. [Mode alignment](../science/routing.md#aligning-the-received-modes-and-scoring-the-channel) · [Sampling estimates](../science/routing.md#passing-to-the-count-law) · [Balanced codes](../references/README.md#balanced-and-antidegradable-erasures)

### M13 · How can a side recover a qubit that physically landed elsewhere?

**Target.** Assume the larger side holds coherent Pauli controls and the auxiliary state factors from them. For input $`|b\rangle`$, apply a Hadamard to the phase control and XOR its value into the shift control. Factor the result into $`|b\rangle`$ and a Bell pair independent of $`b`$.

**Role.** Linearity gives recovery even when the qubit is entangled with the reference or in superposition with vacuum. This is the quantum operation behind the switch.

**Dependencies.** M04, M11. [Hidden subsystem recovery](../science/routing.md#exact-local-extraction-on-a-good-cut) · [Amplitude check](../verification/README.md#coherence-across-a-single-cut)

### M14 · Which binary matrix makes that recovery possible?

**Target.** Demand independent projected columns on the large side and spanning filler columns on the small side. Write the latter’s residual as $`Jr'+Cv`$. Solve $`CD=J`$ and change $`v`$ to $`v+Dr'`$ on the large side so the residual depends only on the new filler.

**Role.** The filler absorbs the control dependence without measuring a key. The two sides may share entangled auxiliary registers that factor from the message.

**Dependencies.** M13. [Bulk isometry](../science/routing.md#the-bulk-state) · [Local change of variables](../science/routing.md#exact-local-extraction-on-a-good-cut)

### M15 · When do two possible counts suffice for exact asymptotic optimality?

**Target.** At counts $`n/2\pm w_n`$ with $`w_n\to\infty`$ and $`w_n=o(n)`$, spend $`O_d(\sqrt{w_n})`$ sites outside the bulk. Verify that both rank margins diverge at the bulk midpoint. Combine unwrapped and protected amplitudes $`\sqrt2 b`$ and $`\sqrt{a^2-b^2}`$ to obtain limiting amplitudes $`a,b`$.

**Role.** One fixed matrix attains $`\lambda(2p-1)`$ when the larger count has probability $`p\ge1/2`$. This is the first case where an asymmetric physical code meets the pair bound.

**Dependencies.** M07, M12, M14. [Single switch and rank margins](../science/complementary-counts.md#a-single-switch)

### M16 · What is lost by distinguishing only the sign?

**Target.** In the independent model, discard the vanishing probability of an absolute margin below $`n^{1/3}`$. Apply one switch with $`p=\Phi(2c)`$ for $`c>0`$. Use the reflected law to prove optimality among codes whose scores approach two sign-dependent constants in mean absolute error.

**Role.** The resulting quadratic gain is $`2/\pi`$ times the pair bound’s gain. The restriction concerns the scores themselves. A binary decision inside a more general decoder need not impose this loss.

**Dependencies.** M08, M10, M15. [One switch under independent losses](../science/complementary-counts.md#applying-one-switch-to-independent-losses) · [Sign restriction](../science/crossover.md#what-the-magnitude-contributes)

### M17 · Which share should a larger majority receive?

**Target.** Pair counts $`z,-z`$ in the Gaussian limit. Set $`t=\tanh(2cz)`$ and $`r=u(z)-1/2`$ for the excess received excitation weight. Complete the square in the paired score to obtain the desired local response $`r=(d+1)t/2+O_d(t^3)`$.

**Role.** This turns the missing gain into a design problem. Several portions of one excitation must move at different count thresholds.

**Dependencies.** M10, M12, M16. [Quadratic optimization](../science/crossover.md#why-the-coefficients-match) · [Finite profiles](../science/routing.md#finite-profile-lemma)

### M18 · Why do separate blocks misplace the thresholds?

**Target.** For a fixed fraction $`a`$ of $`N`$ fair coordinates, subtract $`a`$ times the total count from the block count. Compute the residual variance $`Na(1-a)/4`$. Formulate the desired substitute using projected ranks of nested binary spaces.

**Role.** The error from separate blocks is as large as the fluctuations that drive the switch. The desired ranks need errors smaller than $`\sqrt N`$ while their slopes differ.

**Dependencies.** M09, M14, M17. [Obstacle and projection lemma](../science/rank.md) · [Slope and error](../science/rank.md#one-finite-block)

### M19 · Can a binary subspace impose a dimension cap?

**Target.** Restrict a rank-$`r`$ map to a uniform $`h`$-dimensional subspace. Let $`\delta`$ be the deficit below $`\min(h,r)`$. Count nonzero kernel vectors or dual annihilators to prove $`\mathbb E(2^\delta-1)\le1`$ and $`\mathbb E\delta^2\le2`$.

**Role.** Averaging selects one subspace with bounded mean square deficit over fair masks. Exact equality with the cap can fail with substantial probability.

**Dependencies.** M18. [Dimension cap](../science/rank.md#cost-of-a-binary-dimension-cap) · [Exact finite enumeration](../verification/README.md#rank-deficit)

### M20 · What does a rare cap do to the slope?

**Target.** Repeat a fixed block and use a joint central limit theorem for rank and count. For standard normal $`G`$ and $`f(G)=\min(G,L)`$, derive $`\mathbb E[Gf(G)]=\Phi(L)`$. Bound the extra regression error by $`2[1-\Phi(L)]/L^2`$.

**Role.** One cap changes the slope slightly. The extra factor $`1/L^2`$ in its error makes many such changes affordable. Bounded fourth moments justify convergence of the mixed moments.

**Dependencies.** M18, M19. [Clipping, regression and tails](../science/rank.md#effect-of-one-cap-on-the-slope-and-error)

### M21 · How can several slopes coexist in one nested family?

**Target.** For each interior slope, choose the first power of $`\Phi(L)`$ at or below it. At each cap repeat the entire current family enough times to control the finite-block error. Sum the geometric error bounds and verify that later repetitions preserve earlier slopes.

**Role.** The retained spaces have small residual variance simultaneously. Strict inclusion gives a positive gap in mean rank for each fixed block.

**Dependencies.** M20. [Selection of nested spaces](../science/rank.md#selecting-the-nested-spaces)

### M22 · How does a construction at special lengths cover every large length?

**Target.** Repeat the chosen finite block and put leftover coordinates only in the full space. Choose cutoffs so that the leftover fraction vanishes and every adjacent mean rank gap divided by $`\sqrt N`$ diverges, even if the original block’s gap is tiny.

**Role.** The cutoffs turn finite existence into a bound on the limit inferior. The large gaps leave enough columns for both controls and filler.

**Dependencies.** M14, M21. [Passage to all lengths](../science/rank.md#passing-to-every-large-length)

### M23 · Does a fair-mask estimate still hold after conditioning on the count?

**Target.** Couple all counts using prefixes of one random permutation. Draw an independent fair binomial count and use the bounded change per coordinate to control every central prefix and complement. Separately, transfer the estimate to nearby product laws using the likelihood ratio’s second moment.

**Role.** An individual count can have vanishing probability. The coupling gives simultaneous control along a random chain without assuming accuracy on every mask of that size.

**Dependencies.** M09, M22. [Change of mask law](../science/rank.md#changing-the-mask-law)

### M24 · Where should the threshold of each layer be placed?

**Target.** For adjacent ranks $`R_{i-1},R_i`$ with slope difference $`s_i>0`$, identify their difference as a quotient dimension. For threshold $`z_i=-t_i`$ choose the number of columns by rounding the fair mean difference plus $`s_i z_i\sqrt N/2`$.

**Role.** All layers now respond to the same standardized count. Ordering the thresholds makes the smaller side’s open layers a prefix and its hidden layers a suffix.

**Dependencies.** M17, M22, M23. [Quotients and thresholds](../science/routing.md#one-set-of-matrices-for-all-counts)

### M25 · Can one fixed set of matrices serve every likely count?

**Target.** Test column independence just above each threshold and filler spanning just below. Choose shrinking margins whose rank gaps still dominate the number of control columns. Use monotonicity along the permutation and its reversal, then average over matrices to fix one successful choice.

**Role.** A good permutation certifies injectivity at the full set. The sender can implement one isometry before it knows the cut.

**Dependencies.** M14, M23, M24. [Simultaneous tests](../science/routing.md#one-set-of-matrices-for-all-counts) · [Isometric implementation](../science/routing.md#the-bulk-state)

### M26 · Do several switches preserve one another’s phases?

**Target.** Solve open layers in order and undo their local Paulis. Lift the hidden filler spans from the last quotient backwards, then absorb all hidden controls in one change of variables. Factor out the auxiliary state and recover the hidden payload coherently.

**Role.** Rank conditions now give a joint statement about the entire quantum state. The actual receiver can perform its part even when the other side does nothing.

**Dependencies.** M13, M14, M24, M25. [Exact local extraction](../science/routing.md#exact-local-extraction-on-a-good-cut) · [Two-input check](../verification/README.md#coherence-across-a-single-cut)

### M27 · How do good cuts produce the predicted fidelity profile?

**Target.** Sum received excitation weights over whole, split and lost layers. Align each surviving color coherently with vacuum. Condition on a central count away from all jumps and bound the header, sampling and rank failure probabilities to obtain vanishing mean absolute score error.

**Role.** The step profile has score $`[A+(d-1)B\sqrt{u(z)}]^2/d^2`$. The estimate accounts for every erasure pattern, including failed decodes.

**Dependencies.** M03, M11, M12, M26. [Scoring](../science/routing.md#aligning-the-received-modes-and-scoring-the-channel) · [Conditional estimates](../science/routing.md#passing-to-the-count-law)

### M28 · How do finitely many switches realize a smooth response?

**Target.** Approximate the cumulative weight $`2u(z)-1`$ on $`z\ge0`$ by finitely many positive jumps. Use the reflected profile on negative counts. At each fixed grid take the large-block limit away from the jumps, then refine the grid.

**Role.** This order of limits proves an achievable lower bound $`L_d(c)`$ for $`u(z)=[1+\tanh(2(d+1)cz)]/2`$ at $`c\ge0`$. It requires no uniform estimate for a growing number of layers.

**Dependencies.** M10, M17, M27. [Refinement](../science/routing.md#refinement) · [Smooth profile](../science/crossover.md#the-gaussian-bounds)

### M29 · Where does the smooth construction fall short?

**Target.** For a branch to lie in the span of the two Bell ranges, derive $`A/B=\sqrt u+\sqrt{1-u}`$. Compare it with $`\sqrt2`$ at positive bias and expand the paired gap through fourth order.

**Role.** For $`D_d=(d^2-1)/d`$, the interval width is $`U_d-L_d=\tfrac34D_d(d+1)^2 c^4+O_d(c^6)`$ near zero from the right. The gap measures what remains unresolved about optimality.

**Dependencies.** M06, M07, M17, M28. [Strict comparison](../science/crossover.md#a-strict-comparison-at-positive-bias)

### M30 · What has been determined about optimal transmission?

**Target.** Combine the paired expansion with $`\mathbb E Z^2=1+4c^2`$ and a bounded fourth moment near zero. First take the lower and upper limits over block length at fixed $`c`$. Then let $`c\downarrow0`$ to obtain

$`F_\pm(c,d)=F_0+D_d c^2+O_d(c^4).`$

**Role.** Both envelopes equal $`F_0`$ for $`c\le0`$. For small positive bias, using the size of the majority recovers the full quadratic gain. The two-count law is exact in the limit. The proof leaves the independent-loss curve at fixed positive bias undetermined.

**Dependencies.** M10, M12, M15, M16, M17, M28, M29. [Theorem and scope](../science/crossover.md#task-and-main-result) · [Coefficient proof](../science/crossover.md#why-the-coefficients-match) · [Independent numerical checks](../verification/README.md#two-receivers-and-the-small-bias-coefficient)

[watrous]: https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf
