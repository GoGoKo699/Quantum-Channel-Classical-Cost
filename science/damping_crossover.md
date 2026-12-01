# A uniform communication law for damping and dephasing

Amplitude damping and phase damping make different contributions to the cost of simulating a qubit output near a pure state. The separate fixed-channel laws leave open how much phase noise is needed to change the alphabet at a given accuracy. The same side-input task admits one bound that is uniform in both damping parameters, including channels that approach the identity as accuracy improves.

## Task and result

Use the [one-way generic simulation model](model.md). Alice knows the input density matrix. Bob holds an independent unknown side system, which may be entangled with a reference. The simulation must reproduce the outcome of the supplied joint measurement. Denote the smallest one-way alphabets at error $`\varepsilon`$ in the statistical and outcome–reference norms by $`M^{\mathrm{stat}}(\varepsilon;\eta,s)`$ and $`M^{\mathrm{ref}}(\varepsilon;\eta,s)`$. Shared randomness is input independent and can have any probability space.

Let $`\mathcal N_{\eta,s}`$ be amplitude damping with survival $`\eta`$ followed by phase damping with coherence multiplier $`s`$ as in [the fixed-channel account](dephased_damping.md). Write $`a=1-\eta`$ and $`b=1-s^2`$. For a fixed lower survival bound $`0\lt\eta_0\le1`$, let $`\eta_0\le\eta\le1`$ and $`1/2\le s\le1`$.

**Theorem.** There are positive constants $`c,C,\varepsilon_0`$ depending only on $`\eta_0`$ such that, throughout this parameter range and for $`0\lt\varepsilon\le\varepsilon_0`$,

```math
J(\varepsilon;a,b)=\int_0^1\frac{dx}{\varepsilon+bx+ax^2},
\qquad cJ\le M^{\mathrm{stat}}\le M^{\mathrm{ref}}\le CJ.
```

The upper protocol is a fixed preparation menu, and the lower bound allows arbitrary physical response effects on Bob's unknown side qubit. The corresponding fixed-length bit count is $`\log_2 J(\varepsilon;a,b)+O_{\eta_0}(1)`$.

### Consequences

| Parameter regime | Alphabet order |
|---|---|
| Identity, $`a=b=0`$ | $`1/\varepsilon`$ |
| No phase noise, $`b=0`$ | $`1/\sqrt{\varepsilon(\varepsilon+a)}`$ |
| Phase damping only, $`a=0`$ and $`b\gt0`$ | $`b^{-1}\log(1+b/\varepsilon)`$ |
| Fixed $`a\gt0`$, $`b\le\sqrt\varepsilon`$ | $`\Theta_\eta(\varepsilon^{-1/2})`$ |
| Fixed $`a\gt0`$, $`b\ge\sqrt\varepsilon`$ | $`\Theta_\eta(b^{-1}[1+\log(b^2/\varepsilon)])`$ |

The $`b=0`$ line follows from $`\arctan\sqrt{a/\varepsilon}/\sqrt{a\varepsilon}`$ for $`a\gt0`$ and its continuous limit. The $`a=0`$ integral is elementary. At fixed $`a\gt0`$, its value changes by factors depending only on $`a`$ if $`a`$ is replaced by 1. For $`b\le\sqrt\varepsilon`$, rescale $`x=\sqrt\varepsilon\,y`$ and compare with the integral of $`1/(1+y^2)`$. For $`b\ge\sqrt\varepsilon`$, split at $`x=\varepsilon/b`$ and $`x=b`$. The middle part has denominator comparable to $`bx`$, while the other two together contribute order $`1/b`$.

For fixed nonzero damping, phase noise changes the scaling once $`1-s^2`$ exceeds the square-root error scale. If amplitude damping also vanishes, the integral tracks the transition to the identity law without fixing an order of limits.

## A fixed menu for the upper bound

### The margin at the two poles

The output Bloch ellipsoid has center $`(0,0,a)`$ and semiaxes $`(s\sqrt\eta,s\sqrt\eta,\eta)`$. Its support in a unit direction of north-polar angle $`\theta`$ is

```math
h(\theta)=a\cos\theta+\sqrt{s^2\eta\sin^2\theta+\eta^2\cos^2\theta}.
```

Rationalization gives the [same support identity](dephased_damping.md#quadratic-contact-of-the-output-ellipsoid) in a form that keeps both small coefficients:

```math
1-h(\theta)=
\frac{a(1-\cos\theta)^2+\eta b\sin^2\theta}
 {1-a\cos\theta+\sqrt{s^2\eta\sin^2\theta+\eta^2\cos^2\theta}}.
```

The denominator lies between $`\eta_0`$ and 3. In the northern hemisphere put $`r=\theta`$, and in the southern put $`r=\pi-\theta`$. In either half, $`2r/\pi\le\sin r\le r`$. Also $`2r^2/\pi^2\le1-\cos r\le r^2/2`$, while $`1\le1+\cos r\le2`$. It follows that the deficit is comparable, with constants depending only on $`\eta_0`$, to $`b r^2+a r^4`$ in the north and to $`a+b r^2`$ in the south. Both comparisons hold at the zero-deficit endpoints as inequalities.

Use a regularized output $`\widetilde\rho=(1-2\varepsilon)\mathcal N_{\eta,s}(\rho)+2\varepsilon I/2`$, with $`\varepsilon\le1/8`$. Its Bloch support is $`(1-2\varepsilon)h`$. Let

```math
f_N(r)=\varepsilon+b r^2+a r^4,\qquad
f_S(r)=\varepsilon+a+b r^2.
```

The regularized support deficits are at least $`c_0 f_N(r)`$ and $`c_0 f_S(r)`$ respectively. One valid common constant is $`c_0=(1/4)\min\{4/\pi^4,4\eta_0/\pi^2,1\}`$. This follows from the lower trigonometric bounds, the denominator bound of 3 and the factor $`1-2\varepsilon\ge3/4`$ multiplying the unregularized deficit.

### Covering and count

In one hemisphere write $`f`$ for its margin polynomial and $`q=f(0)`$. Divide its polar interval into a cap and full dyadic annuli. Starting at $`\pi/2`$, halve the boundary until the cap radius is at most $`\sqrt q`$. Every annulus is then $`[R,2R]`$, with $`R\ge\sqrt q/2`$. Cover that annulus by sphere vertices at angular distance at most $`\sqrt{c_0 f(R)}`$ from every direction in it. In the cap use distance $`\sqrt{c_0 q}`$.

For explicit vertices in a region $`[r_-,r_+]`$, use equally spaced polar angles including both endpoints and equally spaced full-ring azimuths. For a requested radius $`d`$, take $`\max\{1,\lceil 2(r_+-r_-)/d\rceil\}`$ polar intervals and $`\max\{1,\lceil 4\pi\sin r_+/d\rceil\}`$ azimuths. Following a nearest meridian and parallel gives distance at most $`d/2`$. Each annulus costs $`O_{\eta_0}(1+R^2/f(R))`$ vertices. Since $`q\le4R^2`$, $`a,b\le1`$ and $`R\le\pi/2`$, we have $`f(R)\le C_1R^2`$ for a numerical $`C_1`$. Monotonicity and $`f(2R)\le16 f(R)`$ give

```math
1+\frac{R^2}{f(R)}\le C_2\int_R^{2R}\frac{r\,dr}{f(r)}.
```

The cap costs $`O_{\eta_0}(1)`$ because its radius is at most $`\sqrt q`$. The total count is consequently bounded by a constant depending only on $`\eta_0`$ times

```math
1+\int_0^{\pi/2}\frac{r\,dr}{f_N(r)}
 +\int_0^{\pi/2}\frac{r\,dr}{f_S(r)}.
```

After $`x=r^2`$, the northern integral has denominator $`\varepsilon+bx+ax^2`$. The southern denominator is at least this large for $`0\le x\le1`$. On $`x\ge1`$ both reciprocal denominators are bounded above by their common value at 1, which is at most $`J`$ by monotonicity. The count is $`O_{\eta_0}(J)`$, since $`J\ge1/(\varepsilon+a+b)`$ absorbs the constant.

For a unit normal with closest supplied vertex at angle $`d'`$, its loss from maximal support 1 is at most $`(d')^2/2`$. The covering radius makes this at most the regularized deficit in every direction. Thus the convex hull of the vertices contains every regularized output by support separation. Alice samples a vertex label from its convex decomposition, and Bob prepares that state and uses the supplied measurement with his actual side system. The half trace distance of the average prepared state from the requested output is at most $`\varepsilon`$. Tensoring with Bob's side-reference state preserves the bound, and measurement with a retained reference is contractive. This is the [reference argument for the existing preparation protocol](amplitude_upper.md#6-uniform-error-mixed-inputs-and-side-references). Local arithmetic, preparation and measurement work are separate from the alphabet.

## A weighted cap for the lower bound

### Purity and angular scale of the target

For a pure input of excited population $`p`$ and arbitrary azimuth, the output has north component $`1-2\eta p`$ and transverse length $`2s\sqrt{\eta p(1-p)}`$. The determinant of the output is

```math
\eta b p(1-p)+\eta a p^2.
```

For $`0\le p\le1/4`$ the dominant eigenvector has polar angle $`r`$ with $`r^2`$ comparable to $`p`$, uniformly for the stated $`\eta,s`$. This follows from the formula for $`\tan r`$, since the north component is between $`1/2`$ and 1 and the transverse length is comparable to $`\sqrt p`$. The ratio $`\sqrt{p(1-p)}/(1-2\eta p)`$ is strictly increasing on this interval: differentiation gives a positive factor times $`1-2(1-\eta)p`$. The output directions, after transposition, therefore fill a north cap of some fixed positive radius depending only on $`\eta_0`$. The smaller eigenvalue is bounded above by twice the determinant. At direction $`u`$ of radius $`r`$, it is therefore at most $`C_3(b r^2+a r^4)`$.

### Positive effect weight

Use the [Bell reduction](model.md#why-one-bell-measurement-is-enough-for-the-lower-bounds) with one unknown side qubit, letting $`u`$ index this cap of transposed output directions. The individual response effects $`F_m(\lambda)`$ at shared seed $`\lambda`$ obey $`0\le F_m(\lambda)\le I`$. Their selected average $`E_u`$ satisfies

```math
\|E_u-T_u\|_\infty\le\varepsilon,\qquad
T_u=\mathcal N_{\eta,s}(\rho_u)^{\mathsf T}/2.
```

Consequently $`\mathrm{Tr}\,E_u\ge1/2-2\varepsilon`$, and $`\langle u^\perp|E_u|u^\perp\rangle\le C_4 f_N(r)`$. Write each nonzero effect as $`F_m=t_m\sigma_m`$, with $`0\lt t_m\le2`$ and $`\sigma_m`$ a state. The probability of selecting an effect, multiplied by its trace, is its trace weight. Fix $`K=8C_4`$ and call a response good at $`u`$ if $`\langle u|\sigma_m|u\rangle\ge1-K f_N(r)`$. By the leakage bound, bad responses contribute at most $`1/8`$ trace weight after selection and seed averaging. Thus the integrated good trace weight is at least $`1/4`$ for $`\varepsilon\le1/16`$. Normalizing responses in this estimate permits the full original effect class.

### Each response covers bounded weighted area

For small enough $`b`$ we can use one fixed small cap $`r\le r_*`$ and a fixed $`\varepsilon_0`$ with $`K f_N(r)\le1/4`$ there. If a response is good, its normalized Bloch direction $`v`$ is defined and is at angular distance at most $`C_5\sqrt{f_N(r)}`$ from $`u`$. Indeed, writing $`\mathbf v`$ for its Bloch vector, goodness gives $`\mathbf v\cdot\mathbf n_u\ge1-2K f_N(r)\ge1/2`$. Dividing by $`|\mathbf v|\le1`$ and using $`1-\cos d\ge2d^2/\pi^2`$ gives the angular claim.

Give the target cap the weighted area measure $`dA(u)/f_N(r)`$, where $`dA`$ is ordinary Bloch-sphere area. We bound the weighted area on which a fixed response is good. The disk $`r\le4C_5\sqrt\varepsilon`$ has weighted area bounded by a constant, using $`f_N(r)\ge\varepsilon`$. Outside it, choose $`r_*\gt0`$ and $`b_*\gt0`$ small enough that $`C_5(r_*+\sqrt{b_*})\le1/4`$, and assume $`b\le b_*`$. If $`R`$ is the north-polar angle of $`v`$, then the angle bound gives

```math
|R-r|\le C_5(\sqrt\varepsilon+\sqrt b\,r+r^2)\le r/2.
```

Here $`a\le1`$ was used. Thus $`f_N(R)`$ and $`f_N(r)`$ differ by at most a fixed factor. All good target directions outside the central disk lie in a spherical cap about $`v`$ of radius $`O_{\eta_0}(\sqrt{f_N(R)})`$, with weighted density at most $`O_{\eta_0}(1/f_N(R))`$. A sphere cap of radius $`d`$ has area at most $`\pi d^2`$ for $`d\le\pi`$, and the same upper bound for a cap defined by any $`d\ge\pi`$. The weighted area of the good set is therefore $`O_{\eta_0}(1)`$, uniformly in the fixed response state.

Integrate the pointwise good trace weight over the target cap and apply Tonelli to the nonnegative weights. At each shared seed an effect has trace at most two, selection probabilities at most one, and bounded weighted good area. Its integrated contribution is at most a constant, so $`M`$ is bounded below by a constant times the total weighted area. Equivalently one may discard selection weights pointwise by replacing them with the indicator that some response is good at the seed. This only needs measurability of the decoder effects and avoids imposing continuity on response probabilities. Using $`\sin r\ge2r/\pi`$ on the fixed cap,

```math
\int_{r\le r_*}\frac{dA(u)}{f_N(r)}
\ge c_6\int_0^{r_*^2}\frac{dx}{\varepsilon+bx+ax^2}
\ge c_6 r_*^2 J(\varepsilon;a,b).
```

The final inequality is substitution $`x=r_*^2 y`$ and monotonicity, with $`r_*\le1`$. This proves the uniform lower bound for $`b\le b_*`$.

### Phase noise bounded away from zero

For $`b\ge b_*`$ the integral is at most $`b_*^{-1}\log(1+b_*/\varepsilon)`$. The [positive-effect scale argument](dephased_damping.md#a-logarithmic-lower-bound-for-arbitrary-physical-decoders) gives order $`\log(1/\varepsilon)`$ uniformly on the stated parameter range. In that proof the lower coherence coefficient $`s\sqrt\eta/8`$ is at least $`\sqrt{\eta_0}/16`$, the small-diagonal coefficient $`1+\eta/2`$ is at most $`3/2`$, and the allowed error threshold is bounded below in terms of $`\eta_0`$. Thus the response weight is bounded below and the geometric scale ratio is bounded above by constants depending only on $`\eta_0`$. The same proof applies at $`\eta=1`$ because it uses these matrix entries and positivity. Together the two lower arguments cover the full range.

## Attribution and scope

The [fixed-channel proofs](amplitude_lower.md) supply the Bell reduction and unweighted cap argument used here. The [fixed dephased-family proof](dephased_damping.md) supplies the scale argument and the original support function. The uniform law uses the varying tolerance at each target direction in both the menu and the converse. [Naik and coauthors](../references/RELATED_WORK.md#naik2026) supply the generic side-input model and depolarizing comparison. [Svegborn, Bernal and Tavakoli](../references/RELATED_WORK.md#svegborn2026) supply the closely related preparation-alphabet framework and isotropic noisy-state-space law.

The lower bounds charge the worst-case one-way alphabet. The upper uses the same model with an entangled receiver-side reference. The assumptions include a positive survival floor and a coherence multiplier at least one half. The earlier fixed-channel law covers $`0\lt s\lt1/2`$ at fixed positive parameters. Complete reset and complete dephasing have separate exact protocols. The crossover result gives order bounds, with optimal finite prefactors, communication interaction and expected rather than worst-case length outside its scope.

[Scientific overview](README.md) · [Verification](../verification/README.md#uniform-damping-crossover) · [Watrous bridge](../learning/ANCHOR.md)
