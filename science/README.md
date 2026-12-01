# Scientific overview

A channel can add noise while retaining one exactly pure output. That small part of its output set can determine whether a classical message can replace the channel in a joint measurement. This project asks how the entire output geometry controls the required communication.

Alice knows the input qubit's classical description. Bob holds an unknown physical quantum system and must combine it with the channel output in a requested measurement. Alice sends a message from a fixed finite alphabet. Shared randomness is unlimited but carries no input information. The [operational model](model.md) states the physical task, the uniform resource bound, and the two error criteria.

## From a physical task to an operator constraint

The unknown side input makes positivity useful. Consider just one possible request: a binary Bell-projector measurement on the channel output and Bob's side qubit. Every message and shared seed selects a physical response effect on that qubit. Agreement with the target for every unknown side state fixes the average effect to one half of the transposed channel output.

This is a necessary consequence of the full task, so it can prove lower bounds for arbitrary physical decoders. It does not assume that Bob prepares an output state. By contrast, a construction is free to prepare a state and perform the requested joint measurement. Trace-distance contractivity then controls both the outcome and its correlations with an untouched reference.

## Exact communication: two sufficient mechanisms and one obstruction

The [exact classification](exact_classification.md) proves that finite exact simulation exists precisely when a qubit channel has no pure output or is entanglement breaking.

If the output image stays strictly inside the Bloch ball, a finite polytope of physical pure-state vertices contains it. Alice expresses the desired output as a convex mixture and sends a sampled vertex label. If the channel is entanglement breaking, its finite measure-and-prepare representation supplies a different finite alphabet. The first mechanism can apply even when the channel preserves some entanglement on an unknown input, because Alice here receives a classical description and may use a nonlinear encoder.

For the remaining channels, choose coordinates at a pure output. Complete positivity gives a normal form whose surviving coherence is linear in a small input amplitude, while a transverse output population is quadratic. A finite random menu of positive effects cannot reproduce this tangent: as the transverse population vanishes, its squared coherence must vanish faster. This obstruction survives arbitrary input-independent shared randomness. A finite contingent-strategy reduction also transfers exact feasibility to uniformly finite public interaction trees.

## Finite error: why amplitude damping costs half a logarithm

The [geometry and examples](geometry_and_examples.md) state the quantitative theorem. For every fixed nontrivial survival probability, the optimal one-way alphabet grows as the inverse square root of the allowed error. Taking its binary logarithm gives half-logarithmic bit cost.

The [lower bound](amplitude_lower.md) examines a cap of nearly pure output directions. Positivity forces a definite response weight to be concentrated near each requested direction. Each available effect can serve only a small area accurately. Integrating the weights over the cap and shared randomness gives a lower bound on the global alphabet.

The [upper construction](amplitude_upper.md) slightly depolarizes the desired output and encloses the regularized image in a pure-state polytope. The output ellipsoid has quartic contact with the Bloch sphere near its pure output. The construction therefore uses a fine mesh near that point and progressively coarser meshes farther away. A support-function comparison proves containment for every output, and a measurable convex decomposition supplies the encoder.

These arguments match the error exponent without identifying all physical simulators with preparation protocols. The lower bound uses the weaker measurement-statistics error; the upper bound satisfies the stronger reference-stable criterion.

## Additional phase noise changes the cost class

The [dephased-damping theorem](dephased_damping.md) keeps the same task and adds any fixed nonzero phase damping after amplitude damping. The pure ground-state output and exact obstruction remain. However, the optimal approximate alphabet is now $`\Theta_{\eta,s}(\log(1/\varepsilon))`$, giving $`\log_2\log(1/\varepsilon)+O_{\eta,s}(1)`$ fixed bits.

The extra phase noise converts quartic sphere contact into quadratic contact. A latitude/azimuth net then needs only a constant number of vertices per dyadic polar scale, and there are logarithmically many scales. The converse uses a different count: positivity forces a constant probability of suitable response effects at every geometric input scale, while each fixed decoder effect can occupy only one of a set of disjoint diagonal-value bins. This remains valid when the shared seed is continuous and Alice changes every selection probability with the input.

The constructive protocol uses one precomputed finite menu for all inputs and needs no shared randomness. Its reference-stable error matches the weaker statistical converse in order.

## The joint accuracy and damping law

When the channel itself changes with the error tolerance, the [uniform crossover theorem](damping_crossover.md) keeps both contributions to the output's purity deficit. At north-polar angle $`r`$, the relevant tolerance is of order $`\varepsilon+(1-s^2)r^2+(1-\eta)r^4`$. A preparation grid uses an angular mesh proportional to the square root of this tolerance. The converse weights each requested output direction by its inverse and shows that each physical response effect covers a bounded weighted area. Both calculations give the same integral after the change of variable $`x=r^2`$. The second pole is accounted for when the channel approaches the identity or phase damping alone.

## Result ownership and reading route

| Question | Canonical source |
|---|---|
| What is supplied, what is charged, and what must be reproduced? | [Operational model](model.md) |
| Which qubit channels have finite exact cost? | [Exact classification](exact_classification.md) |
| What is the sharp approximate theorem and what does it mean? | [Geometry and examples](geometry_and_examples.md) |
| Why does arbitrary shared randomness fail to lower the exponent? | [Cap-area converse](amplitude_lower.md) |
| How does a single finite global alphabet achieve that exponent? | [Adaptive-net construction](amplitude_upper.md) |
| Why does extra phase noise produce a logarithmic alphabet? | [Dephased-damping theorem and proofs](dephased_damping.md) |
| What is the uniform cost as the damping parameters and required error change together? | [Uniform crossover theorem](damping_crossover.md) |
| Which ingredients are inherited from prior research? | [Related work](../references/RELATED_WORK.md) |
| How can the matrix identities and error propagation be reproduced? | [Verification](../verification/README.md) |

The [Watrous bridge](../learning/ANCHOR.md) supplies a focused introduction and convention dictionary. The [30-milestone map](../learning/MILESTONES.md) assembles the background before following the proof mechanisms to their combined conclusion.

The quantitative theorems concern one-way, uniform worst-case communication. The crossover theorem applies with a positive survival floor and coherence multiplier at least one half. Optimal interactive cost and finite expected communication are separate questions. The numerical checks validate concrete identities and examples. The proofs above establish the universal claims.
