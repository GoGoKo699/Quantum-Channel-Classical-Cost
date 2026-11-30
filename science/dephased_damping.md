# Additional phase noise changes the accuracy law

Amplitude damping retains a pure ground-state output and requires an alphabet of order $`\varepsilon^{-1/2}`$ at error $`\varepsilon`$. Add any fixed nonzero amount of phase damping. The pure output and the exact finite-message obstruction survive, but the optimal approximate alphabet becomes logarithmic. This page proves both directions in the same [generic simulation model](model.md).

## Channel, task and theorem

Use the survival convention $`0\lt\eta\lt1`$. After amplitude damping, apply the phase-damping channel $`\mathcal D_s`$ that preserves diagonal entries and multiplies off-diagonal entries by $`s`$, where $`0\lt s\lt1`$. Thus

```math
\mathcal N_{\eta,s}
\begin{pmatrix}a&c\\\overline c&b\end{pmatrix}
=\begin{pmatrix}
a+(1-\eta)b&s\sqrt\eta\,c\\
s\sqrt\eta\,\overline c&\eta b
\end{pmatrix}.
```

Here $`s=1`$ means no additional phase noise; the parameter is a coherence multiplier, rather than a phase-flip probability. A Kraus realization of $`\mathcal D_s`$ uses $`\sqrt{(1+s)/2}\,I`$ and $`\sqrt{(1-s)/2}\,Z`$.

Alice knows the complete classical description of the input qubit. Bob holds an unknown physical side system and a requested joint measurement. They have arbitrary input-independent shared randomness, no shared entanglement and no quantum communication. The charged resource is one message from a fixed worst-case alphabet of size $`M`$. The statistical error is uniform total variation distance. The stronger reference error also retains the correlations of the classical outcome with an untouched reference of Bob's side input. Neither criterion concerns an unknown entangled input at Alice.

**Theorem.** For each fixed $`0\lt\eta,s\lt1`$, positive channel-dependent constants and a positive error threshold satisfy

```math
c_{\eta,s}\log(1/\varepsilon)
\le M_{\mathcal N_{\eta,s}}^{\mathrm{stat}}(\varepsilon)
\le M_{\mathcal N_{\eta,s}}^{\mathrm{ref}}(\varepsilon)
\le C_{\eta,s}\log(1/\varepsilon).
```

Consequently, for either convention, the fixed-length bit cost is

```math
\left\lceil\log_2 M_{\mathcal N_{\eta,s}}(\varepsilon)\right\rceil
=\log_2\log(1/\varepsilon)+O_{\eta,s}(1).
```

The lower bound allows arbitrary physical decoders, continuous shared randomness and input-dependent message probabilities. The upper protocol prepares from one finite menu and needs no shared randomness. Local computation and state preparation are accounted for separately below; the theorem optimizes the alphabet, not execution time.

Despite this smaller approximate cost, exact finite simulation is impossible. The ground state remains pure and the pure-output normal form has nonzero coherence multiplier $`s\sqrt\eta`$. The [exact classification](exact_classification.md#structure-at-a-pure-output) therefore applies. Directly, the normalized Choi state's partial transpose has a principal block

```math
\frac12\begin{pmatrix}0&s\sqrt\eta\\s\sqrt\eta&1-\eta\end{pmatrix},
```

whose determinant is $`-s^2\eta/4\lt0`$. The channel is not entanglement breaking.

## Quadratic contact of the output ellipsoid

The Bloch image has center $`(0,0,1-\eta)`$ and semiaxes $`(s\sqrt\eta,s\sqrt\eta,\eta)`$. Its support in a unit direction of polar angle $`\theta`$ is

```math
h(\theta)=(1-\eta)\cos\theta
+\sqrt{s^2\eta\sin^2\theta+\eta^2\cos^2\theta}.
```

Write $`c=\cos\theta`$, $`a=1-\eta`$ and $`R=\sqrt{s^2\eta(1-c^2)+\eta^2c^2}`$. Rationalization gives the exact identity

```math
1-h(\theta)
=\frac{(1-c)\big[a(1-c)+\eta(1-s^2)(1+c)\big]}{1-ac+R}.
```

The denominator is positive, since $`1-ac\ge\eta`$, and at most three. Put

```math
m=\min\{1-\eta,\eta(1-s^2)\},\qquad
\kappa=\frac{4m}{3\pi^2}\gt0.
```

The bracket in the numerator is at least $`2m`$. The elementary inequality $`1-\cos\theta\ge2\theta^2/\pi^2`$ on $`[0,\pi]`$ yields the global bound

```math
1-h(\theta)\ge\kappa\theta^2.
```

In particular, the only sphere contact is the north pole. The local expansion makes its change from pure amplitude damping explicit:

```math
1-h(\theta)=\frac{1-s^2}{2}\theta^2+O_{\eta,s}(\theta^4).
```

At $`s=1`$ the quadratic term vanishes and the [quartic amplitude-damping contact](amplitude_upper.md#1-the-output-ellipsoid-and-its-sphere-contact) returns. This change controls the alphabet exponent.

## A finite preparation menu with logarithmic size

Take $`0\lt\varepsilon\le1/4`$, $`\delta=2\varepsilon`$, and regularize the desired output:

```math
\widetilde\rho=(1-\delta)\mathcal N_{\eta,s}(\rho)+\delta I/2.
```

Its Bloch image $`\mathcal K`$ has support deficit

```math
1-h_{\mathcal K}(\theta)
=\delta+(1-\delta)(1-h(\theta))
\ge\delta+\frac\kappa2\theta^2.
```

We construct one finite set of unit Bloch vectors $`V`$ whose convex hull contains $`\mathcal K`$. Set

```math
R_0=\sqrt\delta,\qquad u=\sqrt\kappa/2.
```

Here $`u\lt1/4`$. Use the following closed polar regions, including both ends of each interval:

| Region | Angular covering radius |
|---|---|
| $`0\le\theta\le R_0`$ | $`r_0=uR_0`$ |
| $`R_j\le\theta\le\min\{2R_j,1\}`$, $`R_j=2^jR_0\lt1`$ | $`r_j=uR_j`$ |
| $`1\le\theta\le\pi`$ | $`r_\infty=u`$ |

There are finitely many regions. The next construction specifies their nets without invoking an uncomputed packing optimum.

### Explicit latitude and azimuth grids

For a region $`[A,B]`$ with required radius $`r`$, let $`w=B-A`$ and choose

```math
L=\left\lceil\frac{2w}{r}\right\rceil,\qquad
\theta_i=A+\frac{iw}{L}\quad(0\le i\le L).
```

Every region here has positive width. For the inner cap and annuli put $`b=\sin B`$; these regions have $`B\le1`$. For the outer region put $`b=1`$. At every latitude use

```math
Q=\left\lceil\frac{4\pi b}{r}\right\rceil,\qquad
\phi_k=\frac{2\pi k}{Q}\quad(0\le k\lt Q),
```

and include the unit vector

```math
v_{ik}=(\sin\theta_i\cos\phi_k,
\sin\theta_i\sin\phi_k,\cos\theta_i).
```

Duplicate pole or boundary vectors may be discarded. Given any normal in the region, its nearest latitude differs by at most $`r/4`$. At that latitude the nearest azimuth differs along the parallel by at most $`b\pi/Q\le r/4`$. Following a meridian and then a parallel gives geodesic distance at most $`r/2`$, hence certainly at most the required $`r`$.

For an annulus, $`w\le R_j`$ and $`b\le2R_j`$, so

```math
L+1\le2/u+2,\qquad Q\le8\pi/u+1.
```

The inner cap has the same order with $`b\le R_0`$. The outer region has $`w\lt\pi`$, $`b=1`$, and also uses $`O(u^{-2})`$ vertices. Each region therefore costs $`O(\kappa^{-1})`$ vertices. The number of annuli is at most $`1+\log_2(1/R_0)`$, proving

```math
|V|\le C\kappa^{-1}\bigl[1+\log(1/\delta)\bigr]
```

for a universal constant $`C`$. The fixed channel supplies $`\kappa`$; the menu is chosen before Alice's input is known.

### Support domination and the message protocol

If a unit normal $`n`$ is within angle $`d`$ of its supplied vertex $`v`$, then $`1-n\cdot v=1-\cos d\le d^2/2`$. In the cap, this loss is at most $`\kappa\delta/8\le\delta`$. In an annulus it is at most $`\kappa R_j^2/8\le\kappa\theta^2/2`$. In the outer region it is at most $`\kappa/8\le\kappa\theta^2/2`$. Thus, in every direction,

```math
h_{\operatorname{conv}V}(n)\ge h_{\mathcal K}(n).
```

The separating-hyperplane characterization of convex containment gives $`\mathcal K\subseteq\operatorname{conv}V`$. Associate to each vertex the physical state $`\tau_k=(I+v_k\cdot\sigma)/2`$. For her known input, Alice finds probabilities satisfying

```math
\widetilde\rho=\sum_kp_k(\rho)\tau_k,
\qquad p_k(\rho)\ge0,\qquad \sum_kp_k(\rho)=1.
```

A triangulation of the finite polytope with an ordered rule for shared faces makes the choice measurable, as in the [amplitude-damping encoder](amplitude_upper.md#5-the-communication-protocol). Alice samples $`k`$ and sends that vertex label. Bob prepares $`\tau_k`$ and applies the requested measurement to it and his actual side input. Although one decomposition needs at most four vertices, the global alphabet contains all possible vertex labels.

The averaged prepared state obeys

```math
\frac12\|\widetilde\rho-\mathcal N_{\eta,s}(\rho)\|_1
\le\delta/2=\varepsilon.
```

Tensoring with any side-reference state preserves this norm. Applying the actual measurement-and-discard channel contracts it. The protocol therefore achieves the stronger reference error for every known mixed or pure input and every allowed side dimension. This proves the theorem's upper bound.

## A logarithmic lower bound for arbitrary physical decoders

Use just the fixed binary Bell measurement and one unknown side qubit. Its [operator reduction](model.md#why-one-bell-measurement-is-enough-for-the-lower-bounds) gives a family of effects $`0\le F_m(\lambda)\le I`$, with the same input-independent shared law $`\mu`$ for every input. Alice may choose completely different measurable probabilities $`p_t(m\mid\lambda)`$ for different inputs, subject to $`\sum_mp_t(m\mid\lambda)=1`$.

Consider the real pure-input path

```math
|\psi_t\rangle=\sqrt{1-t^2}|0\rangle+t|1\rangle,
\qquad 0\lt t\le1/2.
```

Its target Bell effect is $`T_t=\mathcal N_{\eta,s}(\psi_t)^{\mathsf T}/2`$. The simulated effect

```math
E_t=\int\sum_{m=1}^Mp_t(m\mid\lambda)F_m(\lambda)\,d\mu(\lambda)
```

satisfies $`\|E_t-T_t\|_\infty\le\varepsilon`$. The target's small diagonal and off-diagonal entries are

```math
(T_t)_{11}=\frac\eta2t^2,\qquad
(T_t)_{01}=\frac{s\sqrt\eta}{2}t\sqrt{1-t^2}.
```

Set

```math
\alpha=\frac{s\sqrt\eta}{8},\qquad B=1+\eta/2,
\qquad 0\lt\varepsilon\le\varepsilon_0
=\min\{1/16,s^2\eta/64\}.
```

For $`\sqrt\varepsilon\le t\le1/2`$, the operator error bounds each matrix-entry error by $`\varepsilon`$. Since $`\varepsilon\le t^2`$ and $`\varepsilon\le\alpha t`$, and the target coherence is at least $`s\sqrt{3\eta}\,t/4\ge2\alpha t`$, we obtain

```math
q_t:=(E_t)_{11}\le Bt^2,\qquad
|c_t|:=|(E_t)_{01}|\ge\alpha t.
```

This is the quantitative population/coherence constraint that every accurate physical simulator must meet.

### Every scale needs a constant weight of suitable effects

For each response effect write $`f_m(\lambda)=(F_m(\lambda))_{11}`$ and $`g_m(\lambda)=(F_m(\lambda))_{01}`$. Positivity and $`(F_m)_{00}\le1`$ give

```math
0\le f_m\le1,\qquad |g_m|\le\sqrt{f_m}.
```

Put

```math
\ell=\alpha^2/16,\qquad H=16B^2/\alpha^2.
```

Split the weighted coherence integral into responses with $`f_m\lt\ell t^2`$, $`\ell t^2\le f_m\le Ht^2`$, and $`f_m\gt Ht^2`$. The absolute low contribution is at most

```math
\int\sum_mp_t|g_m|\mathbf1_{f_m\lt\ell t^2}\,d\mu
\le\sqrt\ell\,t=\alpha t/4,
```

because the total integrated selected probability is one. The absolute high contribution is at most

```math
\int\sum_mp_t|g_m|\mathbf1_{f_m\gt Ht^2}\,d\mu
\le\frac{q_t}{\sqrt H\,t}
\le\frac{B}{\sqrt H}t=\alpha t/4.
```

The middle contribution must therefore have magnitude at least $`\alpha t/2`$. Each of its summands has $`|g_m|\le\sqrt H\,t`$. Hence its integrated selected probability is at least

```math
p_*:=\frac{\alpha}{2\sqrt H}
=\frac{\alpha^2}{8B}\gt0.
```

In particular,

```math
\mu\!\left\{\lambda:\text{some }m\in[M]\text{ has }
f_m(\lambda)\in[\ell t^2,Ht^2]\right\}\ge p_*.
```

This implication discards the input-dependent selection weights. It remains valid for arbitrary continuous shared randomness.

### Count disjoint geometric scales

Choose $`R=2\sqrt{H/\ell}\gt1`$ and

```math
t_j=\tfrac12R^{-j},\qquad
0\le j\lt K,\qquad
K=1+\left\lfloor
\frac{\log(1/(2\sqrt\varepsilon))}{\log R}\right\rfloor.
```

Every selected $`t_j`$ lies in $`[\sqrt\varepsilon,1/2]`$. The intervals $`[\ell t_j^2,Ht_j^2]`$ are pairwise disjoint: the next one's upper endpoint is one quarter of the previous one's lower endpoint. At a fixed shared seed, its $`M`$ fixed diagonal values $`f_m(\lambda)`$ can occupy at most $`M`$ such bins. Summing the occupied-bin indicators and integrating over the shared seed therefore yields

```math
M\ge p_*K.
```

Since $`\eta,s`$ are fixed, so are $`p_*`$ and $`R`$. Thus $`K=\Theta_{\eta,s}(\log(1/\varepsilon))`$, proving the lower bound. A value above one at the high end of an early bin is harmless; the argument bounds the weight forced into that bin, not an assumption that an effect has every possible value. Restricting to sufficiently small error gives arbitrarily many usable scales.

The proof does not assume a common $`p_t`$ across inputs, normalized response states, a discrete shared seed, or continuity in the input. Measurable stochastic kernels suffice. It uses positivity of the actual diagonal $`q_t`$ in the high-response estimate and probability normalization in the low-response estimate. These are the reasons a rare selection from a continuous random codebook cannot bypass the count.

## Implementation, attribution and limits

For a fixed requested error, Alice and Bob can construct and store the latitude/azimuth menu once. It contains $`O_{\eta,s}(\log(1/\varepsilon))`$ vertices and requires two angular specifications per vertex. On each run, Alice evaluates the known channel output, computes a convex decomposition in the fixed menu, samples a label and sends $`\lceil\log_2|V|\rceil`$ bits. The theorem charges this alphabet. It provides no optimized bound for classical arithmetic, triangulation or probability sampling.

Bob can prepare a menu state at angles $`(\theta_k,\phi_k)`$ by preparing one qubit in $`|0\rangle`$ and applying $`R_z(\phi_k)R_y(\theta_k)`$, up to a global phase. He then performs the supplied joint measurement using his side system. State synthesis and that measurement are physical costs in addition to the classical message; an arbitrary supplied POVM is not claimed to have a uniform small gate implementation. The proof uses ideal known controls and probabilities. If finite arithmetic, state synthesis or sampling adds a uniform preparation error $`\xi`$ in half trace norm, allocate, for example, half the target error to the analytical construction and half to $`\xi`$. Contractivity gives the total error, and the alphabet retains the same order. A finite menu does not by itself bound its numerical description length. For a simple finite-precision allocation, round each prepared vertex angle with absolute error at most $`\xi/4`$; the resulting pure-state half trace distance is at most $`\xi/4`$ by the rotation path length. Round the at-most-four nonzero decomposition probabilities to a dyadic distribution with total variation error at most $`\xi/2`$, which needs $`O(\log(1/\xi))`$ bits per probability using a residual correction on one entry. These two errors sum to at most $`3\xi/4`$ in the averaged prepared state. This gives a sufficient precision budget, while evaluation of the convex decomposition remains separately charged classical work.

The generic side-input task and exact depolarizing examples come from [Naik and coauthors](../references/RELATED_WORK.md#naik2026). Shared-randomness state-preparation alphabets and their isotropic-noise cost are also studied by [Svegborn, Bernal and Tavakoli](../references/RELATED_WORK.md#svegborn2026). Here the anisotropic family retains an exactly pure output. Its quadratic contact, explicit logarithmic menu and positive-effect geometric-scale converse establish the different fixed-family accuracy law. The lower decoder class is broader than state preparation.

The result fixes both parameters before $`\varepsilon\to0`$. At $`s=1`$ the [amplitude-damping law](geometry_and_examples.md#the-sharp-amplitude-damping-theorem) is $`\Theta_\eta(\varepsilon^{-1/2})`$; at $`s=0`$ an entanglement-breaking two-label protocol is exact. At $`\eta=0`$ reset needs no bits. The theorem does not interchange these limits or provide an optimal joint crossover. The case $`\eta=1`$, optimal interactive cost and expected communication are outside this statement. The [finite verification](../verification/README.md#additional-phase-noise) checks channel identities, the explicit menus and the proof's inequalities; it does not establish the universal asymptotic theorem by fitting a slope.

[Scientific overview](README.md) · [Output geometry](geometry_and_examples.md) · [Watrous bridge](../learning/ANCHOR.md)
