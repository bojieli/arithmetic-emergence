---
title: "Can a computation produce clocks, particles and a shared geometry?"
subtitle: "Four further rounds of experiments on seven physical concepts and light"
---

**Short answer.** In one reversible system a single disturbance can remain localized, keep time and scatter another wave. The earliest signal still arrives on schedule. The result draws an experimentally testable distinction between a change in a waveform and a change in the causal relation between places.

We tested a specific hypothesis about computation. Treat distinct combinations of reversible operations as candidate locations. Two operations change the state by X(x,y,z) = (x+1,y,z) and Y(x,y,z) = (x,y+1,z+x). Their inverses provide the other two neighbors. A rectangular sequence of moves with side lengths a and b adds ab to z. This is the integer Heisenberg group. It gives arithmetic a precise role in deciding which routes return to the same location.

Our initial wave model updated each amplitude by adding its four neighbors' average and subtracting its previous value. A pulse spread out. To see whether a persistent object could exist we added the same amplitude-dependent restoring force at every site. The following findings describe that model. Other experiments use deliberately different systems as controls. No single simulation produces all seven properties of our universe.

# The strongest combined experiment

**A localized pulse can keep time.** The restoring force strengthens above a threshold. We chose its strength to permit an oscillation repeating every three updates. At the exact coefficient, even a single-site launch in a specified amplitude interval keeps over 52% of the instantaneous squared displacement at its launch site forever with time-symmetric initialization. This follows from a bound on the solution of the infinite network. At another amplitude a finite simulation showed strong amplification. Stability depends on the preparation.

Two successive signs at the center distinguish the three phases. We proved a bound allowing errors in both starting frames and checked 4,608 phase readings. This is a local clock modulo three. It presupposes an order of updates and cannot count unobserved complete cycles.

**A second pulse detects the oscillator.** The receiver lies four steps from its transmitter, with the oscillator halfway between them. In three finite systems the receiver first sees the pulse at tick four. At tick five its record starts to differ from the empty network. The source alters the local restoring force. It leaves the earliest path intact. Raising the source's conserved energy within this regime by a factor of 25/9 leaves the probe response unchanged within numerical precision.

**Conservation has a limit.** Within the same amplitude ranges a quadratic energy stays constant. When sites cross thresholds that quadratic can change, even if all sites eventually return to their original range. The energy report gives a constructive counterexample and specifies the class of global conservation laws excluded. Calling any long-lived oscillation a physical particle would skip questions about transport, interactions and a common energy law.

# What an observer can infer

**Time.** A longest chain of events can estimate elapsed time in a uniformly sampled flat spacetime. Two event distributions can give identical order and different elapsed times. Calibration of the event density matters.

**Space.** With 10% of causal links deleted, the local reconstruction recovered 90.88% of neighbor pairs and introduced no false pairs. Spurious links break that guarantee. In a second model, 24 repeated observations with partially reliable event names recovered every pair in 40 of 40 simulated graphs. Persistent false links survived repetition.

**Distance.** For 7,078 noisy signals pooled over 4,096 launches, a threshold correctly timed 463. Fitting the whole signal got 7,077 distances right using a complete bank of predicted signals. With previously unseen signal shapes accuracy fell to 91.28%. A wrong coupling caused 940 errors even in the absence of noise. This is a calibrated inverse problem.

**Dimension.** A three-counter model with a rotating selector can temporarily look four-dimensional, then return to three. Keeping an unlimited record of full turns produces four-dimensional growth permanently. An observer restricted to the counters and current heading sees identical histories in both systems. Which distinctions can be physically measured is therefore part of the hypothesis.

**Energy.** Two suitably timed phase observations distinguish 4,160 candidate oscillation frequencies under a specified error budget. Scaling all masses preserves the observed undriven paths while changing their energies. An independently calibrated impulse distinguishes those cases.

**Gravity.** Simulated radar recovered prescribed optical curvature. Instrument delay also made a flat geometry appear curved. Exchanging clocks among sites corrected certain biases. We constructed distinct geometries that agree on all sampled clocks and light paths yet differ in curvature at the center. These tests measure what can be inferred from a known geometry. They supply no law by which energy creates it.

**Light.** A scalar and a Maxwell model can agree on propagation speed. Even two polarizations can be reproduced by two scalar waves given access to nonlocal operations. Restricting how signals are prepared and observed locally leads to a test using six small loop excitations. The technical study gives a sharp bound on the mismatch of spatial first moments under its assumptions.

# Which findings require multiplication?

We changed the rule for when two sequences describe the same location. One version keeps the integer product, a second erases it by letting X and Y commute, and a third imposes no relations beyond reversibility. All have four neighbors. With the same revised restoring force all three admit a localized clock when initialized with the corresponding profile. The clock alone is therefore weak evidence for any particular arithmetic.

A return experiment separates these controls. Of the 65,536 possible eight-step sequences, 4,900 return on the square grid, 2,156 in the integer Heisenberg group and 2,092 on the tree. Keeping only the product modulo 16 gives exactly the same return counts as unlimited arithmetic through step 15. A difference first appears at step 16.

The revised force also makes the clock less dependent on fine tuning. For a specified interval of force parameters and starting amplitudes, two consecutive equal single-site launches suffice to retain over 59% of squared displacement at the launch site at every tick. This is a separate construction from the earlier 52% result.

# Can the signals reveal the multiplication rule?

Imagine access to every transmitter and receiver but no direction labels. In our ideal model a single pulse tells us which sites are neighbors. Counting eight-step circuits then identifies straight and turning paths and aligns direction labels across the graph. We recovered each central period in 15 scrambled networks and checked 37,500 signed rectangles. The endpoints encode multiplication modulo the recovered period. The method needs exact adjacency, stable identities and assumptions about the family. Two legitimate small-period arithmetic networks failed this particular test. Finite comparisons cannot establish unbounded arithmetic.

# How to inspect the evidence

The archive contains four experiment folders. From each folder run **python3 verify.py** with Python 3.10 or later, assertions enabled and a C++17 compiler. Each verifier copies only source files to temporary storage and regenerates every JSON output. All 21 matched byte for byte on the build machine. A separate one-dimensional propagation control is included in probe-tests. Run **sh run.sh** there. Rebuild this document using **python3 followup/build.py** with Pandoc. The numerical reports distinguish exact arguments, finite computations, model assumptions and failure cases. All data are synthetic. These experiments are exploratory and have not been independently peer reviewed.
