---
title: "Which physical predictions depend on multiplication?"
subtitle: "Evidence and reproducibility guide"
lang: en
---

[Read the article](article.md) · Open all methods (`methods.html`) · [Prior work](prior-work.md)

**The strongest control is exact.** Two connected systems of 4,500 sites have different arithmetic and different diameters. If two successive wave readings are uniform over the internal counter at each location, the two systems give identical predictions forever. The same data can therefore support different microscopic descriptions.

## Shared model

At each state let u and v be the present and preceding amplitudes. Let S be the sum of current amplitudes at six neighbors. With one tick equal to 0.2 model time units, the next amplitude is

$$1.72u-v+0.04 S+0.004u\log u^2.$$

At zero the logarithmic product is defined by continuity. X advances x, Y advances y and adds x to z, W advances w. Each has an inverse. The periods of x, y, z and w are 10, 10, 5 and 9 in the small system. Larger tests change the periods. The equation, clock tick and coefficients are assumptions.

## 1. From observations to the algebra

The endpoint decoder (`methods.html#r36-discovery`) searches for a central transformation. The uncolored graph test (`methods.html#r37-anonymous`) infers axes from short cycles. The combined test (`methods.html#r38-joint`) starts from wave measurements and recovers the connections. An extra force that vanishes at every calibration amplitude fits all training measurements and changes the forecasts. A broader equation search (`methods.html#r37-induction`) uses a separate 35-channel model.

## 2. From the algebra to a measurement

The summed detector (`methods.html#r39-readout`) distinguishes all 25 products modulo five with a calibrated reference. The independent implementation (`methods.html#r40-validation`) tests synchronized launch and timing errors. A common internal seed (`methods.html#r40-unlabeled`) reduces preparation requirements. Averaging over internal states (`methods.html#r39-coarse`) can leave the period ambiguous.

## 3. The decisive comparison

The connected control (`methods.html#r41-quotient`) removes rectangle multiplication while preserving the wave update. The perturbation test (`methods.html#r41-visibility`) shows how sensitivity returns. Around a positive uniform background, halving the internal variation cuts the first measured difference about fourfold. Around zero it halves the difference. The nonlinear force is singular in its derivative at zero.

**Space and distance.** Source and station reconstruction (`methods.html#r38-radar`) requires a calibrated wave law. Growth at different scales (`methods.html#r38-dimension`) distinguishes a measured exponent from a law selecting dimension.

**Time and relativity.** Causal order and timing (`methods.html#r37-order`) use a separate sampling experiment. Three oscillators (`methods.html#r41-clocks`) use the shared rule. Magnetic deflection (`methods.html#r33-orbit`) and phase on bent paths (`methods.html#r34-bent`) require complex fields and different assumptions.

**Energy and matter.** Energy inference (`methods.html#r38-energy`) tests the original rule. Exact conservation (`methods.html#r39-conserve`) changes the local update and retains the product signal (`methods.html#r40-secant`). Pulse motion (`methods.html#r38-packet`) and the matched graph comparisons (`methods.html#r41-mobility`) distinguish localization from transport of the internal state.

**Light and gravity.** Photon tests (`methods.html#r39-photons`) examine the scalar model. Background fields (`methods.html#r38-gravity`) alter the later waveform. Equal-energy preparations (`methods.html#r41-backreaction`) still scatter differently. Variable bonds (`methods.html#r39-link`) change the propagation law. Gravitational lensing (`methods.html#r29-lens`) uses Einstein’s equations as an input.

## 4. What could select a common physical limit?

Dimension and stability (`methods.html#r42-select`) checks whether three dimensions are preferred. Clock refinement (`methods.html#r42-clocklimit`) changes the axial and temporal mesh. Internal transport (`methods.html#r42-carrier`) follows the part of a moving pulse that distinguishes counter states. A local symmetry change (`methods.html#r42-coupling`) makes the loop visible to otherwise insensitive waves. Distant probes (`methods.html#r42-far`) compare directional effects with averages over a whole shell.

## 5. Two clocks on one object

Clock comparison (`methods.html#r43-sameobject`) and event order (`methods.html#r43-ratio`) test the mean and internal pattern of one packet. The order reversal depends on detector phase (`methods.html#r44-phase`) and disappears under joint refinement (`methods.html#r44-orderlimit`). Rate convergence (`methods.html#r44-axial`) and preparation controls (`methods.html#r44-preparation`) quantify the remaining discrepancy. Transport across dimensions (`methods.html#r43-transport`) and restricted observers (`methods.html#r43-invariant`) test where the internal pattern is accessible.

## 6. Size, resolution and causal reach

Clock size sweep (`methods.html#r45-size`) varies length independently of resolution. Transverse graphs (`methods.html#r45-axis`) isolate the symmetry of the axial equation. Counter size (`methods.html#r45-period`) changes the magnetic phase unless the harmonic is rescaled. Signal speed (`methods.html#r45-speed`) tests calibration independent of moving clocks. Probe interpretation (`methods.html#r43-observer`) and ring length (`methods.html#r45-gravsize`) separate returning waves from the physical interpretation of a change in frequency.

## 7. Large-volume tests and their limits

First returns (`methods.html#r46-return`), GPU size sweep (`methods.html#r46-box`), longer observation (`methods.html#r47-duration`) and an unwrapped spatial calculation (`methods.html#r47-cone`) separate numerical size convergence from a causal bound. The initial counter sweep (`methods.html#r46-counter`), larger counter (`methods.html#r47-large`), fixed width comparison (`methods.html#r47-horizon`), unwrapped counter test (`methods.html#r47-conecounter`) and repeated profiles (`methods.html#r47-period`) vary a different parameter.

Information transport (`methods.html#r47-carrier`) and two clocks (`methods.html#r47-clock`) show why a local readout and the fraction of variation in the core are different diagnostics. CPU density controls (`methods.html#r46-collective`) and large GPU populations (`methods.html#r47-collective`) test whether increasing the number of sources improves the proposed common clock scaling.

These are mathematical and numerical studies. Replaying a simulation checks reproducibility. Reusing a graph under different names tests invariance to labeling. Neither supplies independent evidence about the universe.

## 8. Which operations can a moving observer still use?

The late time comparison (`methods.html#r49-boundary`) asks a different question from early signal convergence. By 1,800 ticks all eight width-80 cases exceeded 1% relative error, two width-160 cases exceeded it and none at width 240 did, relative to a width-320 reference. This controls those measurements only.

Direction (`methods.html#r49-direction`) and localization of the sign difference (`methods.html#r50-failure`) separate an inadequate detector from actual separation. Product readout (`methods.html#r49-algebra`) requires a reference. Weakening the shift (`methods.html#r51-mixture`) and coherent reconstruction (`methods.html#r51-equivalence`) demonstrate how access to extra readings changes the question.

The kinetic bound (`methods.html#r52-selection`) and the area test (`methods.html#r52-lattice`) apply to a new dynamics with long jumps. An allowed operation in these calculations need not occur spontaneously. The clock reversal (`methods.html#r51-metric`), distance decoder (`methods.html#r49-distance`) and gauge extension (`methods.html#r49-light`) test separate limits of the shared scalar description.

[Delayed-input plan](program.md) · [Joint experiment plan](../round55/program.md)

## 9. Carrying a product and computing it

In the moving product control (`methods.html#r52-product`), a prepared label survived even with the arithmetic disabled during propagation. The delayed input test (`methods.html#r54-late`) changes which operation the rule must perform. It has a different launch, measurement and time scale from the localized pulse (`methods.html#r52-mobile`). The studies do not yet demonstrate a mobile calculator.

Alternative operations (`methods.html#r52-left`) expose a limitation of the energy argument. Rotational covariance (`methods.html#r53-rotation`) shows how the assumed transformation law for a counter can select a dimension. Clock refinement (`methods.html#r52-clock`) and the static bound (`methods.html#r52-universal`) test the same long jumps with different probes.

## 10. Independent tests of the revised explanation

The fixed-time replay (`methods.html#r54-replica`) changes the solver, timing and detector. The calibrated single launch (`methods.html#r54-single`) fails under a small perturbation. The tilted lattice (`methods.html#r53-tilt`) distinguishes the full rectangle from its projected steps. Vector counters (`methods.html#r54-vector`) allow a symmetric preparation whose components separate.

Localized pulses (`methods.html#r53-localized`) were checked under changes in volume and spacing. Unboosted launches (`methods.html#r53-independent`) test rate predictions for a separate slab geometry. Driven sources (`methods.html#r53-response`) produce an apparent inverse-distance amplitude that carries outward energy. The tests use different preparations and their successes cannot be combined into a single successful observer.

## 11. Why correct decoding is insufficient

The first interaction on a moving background (`methods.html#r55-passage`) and comparison of the overlapping detectors (`methods.html#r55-contrast`) motivated the disjoint detector and blank controls (`methods.html#r55-aperture`). The adversarial background (`methods.html#r55-robust`) gives a separate mathematical limit on spatial pooling. Rotated preparations (`methods.html#r55-vectorread`) test the role of a shared phase reference.

The clock forecast (`methods.html#r55-radiation`) uses an early observation to identify the moving core. Probe refraction (`methods.html#r55-probe`) tests whether an inward response follows the same law for different sources.

## 12. A written bit and an arithmetic result

The write experiment (`methods.html#r56-write`), radius comparison (`methods.html#r56-window`) and equal-work control (`methods.html#r57-work`) support late retention with a supplied pilot. Dense radius-four readings (`methods.html#r57-contiguous`), radius-five readings (`methods.html#r57-radius5`) and radial modes (`methods.html#r57-spectral`) explain why the sampling interval matters. The controlled translations (`methods.html#r56-leftgate`) require an additional routing apparatus.

Phase inputs (`methods.html#r57-fourier`) and the sign ambiguity (`methods.html#r57-phase`) predict the readable phase. Moving slab (`methods.html#r57-slab`) and dense capture (`methods.html#r57-capture`) assess where that signal resides. Matched clock speeds (`methods.html#r56-amplitude`) and clocks after a write (`methods.html#r57-jointclock`) have different geometries. Source scaling (`methods.html#r56-scaling`) and the response-function bound (`methods.html#r56-similarity`) limit one possible explanation of gravity.

## 13. What the detector contributes

The independent slab calculation (`methods.html#r58-replica`) verifies every archived decision and shows why losing the phase-setting origin matters. Moving envelope inputs (`methods.html#r58-envelope`) and a three-dimensional launch (`methods.html#r58-finite`) test localization. Full-volume readout (`methods.html#r59-volume`) measures what the central plane omits. The two-reading detector (`methods.html#r59-filter`) tests the effect of a receiver’s own memory. The every-tick binary readout (`methods.html#r58-ticks`) concerns a different external writing procedure.

[Latest joint criteria](../round59/program.md)

## 14. What an observer can reconstruct

Low-energy geometry (`methods.html#r59-geometry`) gives different microscopic graphs with identical accessible dynamics. Ranging (`methods.html#r59-ranging`) fails for the receding receiver. Spatial erasure (`methods.html#r60-erase`) asks whether the interior is necessary for a later answer. Spatially separated readings (`methods.html#r60-instant`) combine information from one time without using previous answers. The latter two analyses use the same trajectory family and a controlled set of phase settings.

The finite-speed controller (`methods.html#r57-causal`) separates the depth of a permutation circuit from the energy and time evolution of the field while it is routed.

Independent velocities and tag geometry (`methods.html#r58-dispersion`) test rate corrections across new speeds. Direction changes (`methods.html#r59-directions`) challenge arithmetic transfer across axes. The original disk readout depends on direction even where concentration passes.

## 15. Does the concentration last?

The spatial receiver (`methods.html#r60-orientation`) changes the order of squaring and summing across the detector. The longer test (`methods.html#r61-long`) uses a fixed strip decoder and changes duration and input size. Sensitivity at first contact (`methods.html#r61-precision`) and reference ambiguity (`methods.html#r61-reference`) quantify separate experimental costs.

[Research plan 7](../round61/program.md)

## 16. What can one evolving field measure?

Single-field multiplication (`methods.html#r63-single`) and its independent CPU test (`methods.html#r63-symmetry`) establish the spatial phase identity. Finite interiors (`methods.html#r64-core`) bound the duration of exact transfer. Boundary controls (`methods.html#r64-edge`) change the two inputs and initial pulse separately.

Localized readout (`methods.html#r63-finite`) and stronger writes (`methods.html#r64-gain`) fail to transfer the direct receiver. Repeated preparations (`methods.html#r62-quadrature`) isolate what extra histories achieve.

Two successive operations (`methods.html#r61-twopass`), replacement with a stored reference (`methods.html#r62-reset`) and local averaging (`methods.html#r63-projection`) test how a moving system accepts another answer. The first answer remains recoverable in control trials.

[Research plan 8](../round64/program.md)

## 17. Can the same field perform the tests together?

Changing propagation at fixed arithmetic (`methods.html#r65-speed`) excludes a unique axial coefficient. Tapering one direction (`methods.html#r65-stripe`) and rotating the encoding (`methods.html#r65-rotate`) isolate how the spatial reference affects a product.

Joint measurements (`methods.html#r66-joint`), time step refinement (`methods.html#r66-time`), axial refinement (`methods.html#r66-mesh`) and estimator sensitivity (`methods.html#r66-estimator`) test the clock and product on the same trajectory. Retention windows (`methods.html#r66-duration`) were selected retrospectively. Changed speeds (`methods.html#r67-transfer`) test transfer. Measured center (`methods.html#r67-self`) uses the written field to locate the receiver.

Harmonic forecasts (`methods.html#r60-harmonic`) and new phase and clock tests (`methods.html#r63-clock`) distinguish decoding a sign from accurate timing. Changed routing schedules (`methods.html#r60-slowgate`), finite switching regions (`methods.html#r63-localgate`) and energy-based reset (`methods.html#r64-adaptive`) measure how much control the apparatus supplies.

Spatial criteria (`methods.html#r67-loss`) locate which comparisons fail across speeds.

[Current research plan](../round96/program.md)

## 18. Which assumptions do the work?

One field in more dimensions (`methods.html#r69-extension`) constructs a spatially localized extension. Force-law requirements (`methods.html#r70-tradeoff`) derive the logarithmic force from a stronger condition on replication. Independent review (`methods.html#r70-review`) checks the proof and constructs an exception. Collective oscillations (`methods.html#r69-collective`) test long waves and static sources, and transverse stability (`methods.html#r70-normal`) tests the effect of localization.

Energy flow (`methods.html#r69-transport`) separates the traveling object from the measured signal. Two shaped writes (`methods.html#r68-matched`), separate changes (`methods.html#r68-isolate`), direction and age (`methods.html#r69-asymmetric`) and localized transfer (`methods.html#r70-localized`) test which preparation effects survive. Receiver latency (`methods.html#r69-observer`) counts communication steps.

Full spatial forecasts (`methods.html#r64-tangent`) test whether a more detailed model predicts changing clock rates. Detecting the next input (`methods.html#r67-autonomous`) and precision limits (`methods.html#r68-precision`) identify extra requirements for a replacement operation.

## Which observations share a law?

Alternating signs (`methods.html#r71-alternating`) motivated the tuned orbit (`methods.html#r72-topband`). Compare the independent spectral check (`methods.html#r72-checkpole`), finite-time field (`methods.html#r72-retarded`), gradient (`methods.html#r73-gradient`), choice of probe (`methods.html#r73-force`), internal sources (`methods.html#r73-selfsource`), bias (`methods.html#r74-bias`) and clock response (`methods.html#r73-testclock`).

Joint inputs and localized field (`methods.html#r74-point`) and larger replication (`methods.html#r75-transfer`) measure different outcomes at different times in shared trajectories. Localized inputs (`methods.html#r77-tunedlocal`) test the reference requirement. Free clocks (`methods.html#r77-tunedclock`) use the second tuned setting in separate runs. Matched launches (`methods.html#r70-correction`) and shape controls (`methods.html#r72-elliptic`) test the information needed for local rate prediction in the earlier model.

Global detuning (`methods.html#r75-detune`), spatial errors (`methods.html#r76-disorder`) and extended probes (`methods.html#r76-probe`) test preparation. Long records (`methods.html#r77-secular`), volume and strength (`methods.html#r78-scaling`) and switching and compensation (`methods.html#r79-compensation`) distinguish the mean from returning radiation.

## Where the counter becomes observable

Two reference waves (`methods.html#r80-cubic`) transfer an arithmetic phase into the counter average. The unforced experiment differs from the driven radial field.

Fixed switching times (`methods.html#r80-ramp`), mode transmission (`methods.html#r81-transmission`) and spherical compensation (`methods.html#r82-shell`) test returning waves and static bias. Short offsets (`methods.html#r80-detuned`), long offsets (`methods.html#r80-longdetune`), removing the mean (`methods.html#r80-projection`), paired sources (`methods.html#r81-antipodal`) and imperfect pairing (`methods.html#r81-symmetrybreak`) probe mean drift. Spatial amplification (`methods.html#r82-infrared`) persists at zero mean. The resonance calculation (`methods.html#r82-resonance`) predicts its narrow wavelength dependence.

## Which conclusions survive a change in the experiment?

Local observation (`methods.html#r83-localphase`) tests what a reference supplies. Motion of a free packet (`methods.html#r81-clockforce`) tests the predicted response of an actual clock. Refining the time step (`methods.html#r85-refine`) and continuous evolution (`methods.html#r85-continuous`) distinguish two sources of instability.

Balanced sources (`methods.html#r83-oddmean`) and third-order prediction (`methods.html#r83-thirdorder`) explain how a mean can arise. Shell sensitivity (`methods.html#r84-shellseed`) and an exact odd symmetry (`methods.html#r85-oddshell`) test control of the mean. Revised spatial weights (`methods.html#r83-isotropic`), arithmetic on the changed graph (`methods.html#r83-decode`) and directional wave speed (`methods.html#r84-angular`) describe a different spatial rule.

## Which inputs are necessary?

Two harmonics in one trajectory (`methods.html#r86-selfreference`) and local frequency estimation (`methods.html#r87-blindphase`) identify conditions for local readout. The two-wave reduction (`methods.html#r88-minimal`) and independent audit (`methods.html#r88-audit`) bound phase errors. Separate operands (`methods.html#r89-collision`), wavelength identification (`methods.html#r90-identify`) and period return (`methods.html#r91-period`) test a different preparation in the original rule. Return measurements and dimension (`methods.html#r87-dimension`) test the ambiguity that survives when the spatial profile is unknown.

Changing the counter shift (`methods.html#r81-twist`) distinguishes phase changes from amplitude changes. Mixed variation (`methods.html#r84-mixed`) predicts how counter differences enter the mean. Time refinement (`methods.html#r86-scaling`) explains the moving resonance. A modified local curvature (`methods.html#r89-opposed`) supports arithmetic inputs (`methods.html#r90-mixing`), with a failed direct observation (`methods.html#r91-late`), simultaneous filtered readout (`methods.html#r92-filtered`) and precision tests (`methods.html#r93-quantized`).

## Can one instrument read the answer, and do two instruments agree?

Routing readings (`methods.html#r96-routing`) counts relay time and finite precision. Equal encounter times (`methods.html#r90-jointcollision`) separate the product from arrival time using the extended rule. Input strength (`methods.html#r94-precision`) and hidden write times (`methods.html#r95-unscheduled`) test the modified force and detector. Confinement (`methods.html#r88-focus`) and sampled energy (`methods.html#r92-energy`) distinguish internal localization from a particle energy. Matched clocks (`methods.html#r85-bands`) compare the static metric and dispersion predictions.
