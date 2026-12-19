# One limiting wave speed, 34 rest frequencies

**All 625 real components of the spatial cell approach the same relativistic dispersion law at fixed macroscopic momentum.** Only one is massless. Five rest levels contain both charged and neutral modes. Two probes at the same frequency can therefore have different responses to the same field even when all their limiting vacuum speeds agree.

## Which limit is being taken?

Start with the [positive bond energy](../../round114/edges/report.md), γ = .001 and b(S) = S/√(1+S²). For each axis the short and fifth links have weights K = κ₀ε² and W = 1+κ₀−K, respectively. Their sum preserves the [marginal checker](../../round110/marginal/protocol.md). Site separation and time step in the measured coordinates are both .2ε. The microscopic update retains its squared step .04. This changes the law with ε. At fixed initial checker amplitude it is a statement about infinitesimal perturbations.

Each fifth step preserves the three spatial residues modulo five and the internal counter. There are 5⁴ = 625 such components. The weak short links split them by a finite amount in macroscopic frequency. At the undisturbed checker the mean S and charged deviation both vanish. The interaction is cubic or higher in perturbations, so the entire vacuum spectrum follows from the unmodified tangent law.

For fixed macroscopic momentum p and a cell eigenvalue ℓ the positive-frequency branch satisfies

    H² → m² + c² |p|²,
    m² = A κ₀ ℓ,      c² = A(1+κ₀),
    A ≈ 1.00000926927,    c ≈ 1.099509049.

Here H is angular frequency in the rescaled time, and m is a rest frequency. Treating these as particle masses would require further physical assumptions. The calculation counts field components, with no assertion of stability as localized objects.

## What the internal cell contributes

The Y step adds X to the counter modulo five. A counter-independent mode is called neutral. A nonconstant counter harmonic is called charged, referring only to its transformation under counter translation.

* **125 neutral components** have ℓ = i a+j b, with a = (5−√5)/2 and b = (5+√5)/2. The integers i and j count axes with fast harmonic ±1 or ±2, respectively. There are ten neutral levels, including one uniform zero mode.
* **500 charged components** have ℓ = 4−t+d where d is 0, a or b for the axial spatial harmonic, and t is one of five roots for each counter pair ±1 and ±2. Each root has multiplicity ten for d=0 and twenty each for d=a,b.
* **34 distinct levels** remain after merging coincidences. The two charged families start at rest frequencies .46467 and .53732, rounded. The largest rest frequency is 1.50584. The full list (`spectrum.json`) includes multiplicities and the sector assignments.

Six charged families coincide with neutral ones at five distinct values a, 2a, b, 5, 2b. At ℓ=5 two charged families with twenty components each coincide with 24 neutral components. The twist preserves only one massless combination. Setting the twist to zero gives five massless combinations. Replacing the twist by two permutes the counter sectors.

An observer averaging over counters sees only neutral modes. Averaging over all spatial residues as well selects the uniform mode at zero macroscopic momentum. A fixed nonzero counter harmonic with equal amplitude on all spatial residues overlaps three of the five transverse bands. For harmonic one, 66.52% of the squared projection lies in its lowest band. For harmonic two it is 72.36%. Selecting a single wave requires further control of the cell profile.

## How quickly do the modes converge?

For three momentum magnitudes through 2, six directions including (2,−3,6)/7 and 13 dyadic scales, the largest error in the group velocity vector divided by c was

* at ε = 1, **50.17%** over all components and **49.69%** for the two lowest charged branches,
* at ε = 1/128, **.0486%** and **.00342%** respectively,
* at ε = 1/4096, **.00152%** and **.00000334%** respectively.

The smooth neutral and two lowest charged branches have errors of order ε². Other branches can have errors of order ε because a spatial harmonic already has nonzero short-link phase before the slowly varying envelope is applied. This also causes a small velocity perpendicular to the applied momentum. The maximum transverse error over all modes was .0486% of c at ε = 1/128.

Four-tick observations resolve the entire low-frequency branch. Eight-tick sampling also shifts the high checker endpoint close to zero frequency. Its apparent gap is .01743604/ε, which exceeds the entire limiting rest range for ε below .011579. No extra gapless species survives from this alias. It can still matter at intermediate scales.

## A matched pair that fails a common clock test

Prepare a neutral wave proportional to cos(2πw/5) and a second-counter-harmonic wave in its lowest transverse eigenvector, spatially uniform along w. Both have ℓ=a. Their vacuum rest frequencies are exactly equal at every ε. Their measured slopes under a common infinitesimal mean Φ differ.

    −(∂Φ H)/(γH) → 0              for the neutral wave,
    −(∂Φ H)/(γH) → 1.00000617946  for the charged wave.

The original bond energy only changes charged stiffness at first order. The neutral response to reversing the weak mean is even. A paired four-step transfer checked both statements with the high checker partner included at every tested scale. A crossing at ε ≈ .03254072 is excluded from the isolated-branch derivative. These statements concern differentiation in the original field units at zero mean. For a bias Φ=εφ of fixed φ the original linear response carries another factor ε. This issue motivates [a separate change of the interaction](../../round118/equal/protocol.md).

[Derivation and replay](methods.md) · [Primary plan](protocol.md) · [Equal-frequency test](equal.md)
