# R1223 · A neutral pulse and two simultaneous clocks on H₅

A freely traveling pulse leaves an ordinary oscillation and a central oscillation **9.01282 and 9.01283 units ahead** of their rest calibrations at weak amplitude. Reversing the pulse leaves both **6.05235 units behind**. Their agreement survives a sixteenfold amplitude increase, even though the prediction from the incident pulse then fails on every post-passage interval. The packet also spreads enough to fail the weak-amplitude localization test for both signs.

## Setup and fixed prediction

Combine the [R1218 launch](../../round1218/central/report.md) with the [R1221 quintic pulse](../../round1221/memory/report.md). All fields evolve under the same time-independent compensated Hamiltonian after launch, B=.95 and Ωh=.8. On the 25-dimensional left-Y-invariant subspace of H₅, right X increments x and right Y adds x to z, modulo five. Use ξ for physical position. The two internal functions are φ=exp(2πix/5) and ψ=v(x)exp(2πiz/5), where v is the positive lowest Harper eigenvector normalized to unit mean square. The commutator acts trivially on φ and multiplies ψ by a fifth root of unity. Linear frequencies are .415627 and .359436. The [graph checks](graph.py) verify the lifted 125-label operator.

Initialize both real parts with equal Gaussian coefficients of width 12 and amplitude A=.009208151015845567 or A/16. Initialize velocities with each imaginary part times its linear frequency and the same envelope. Add a common neutral field departure bF(ct−ξ−96) and its traveling derivative at t=0, with b=r−1 and c=√B. F rises from 0 to 1 over length 32 by 10s³−15s⁴+6s⁵ with s the fractional distance along the rise, falls by reflection over 32, and vanishes elsewhere. Bond displacements start equilibrated and bond velocities vanish. The periodic length is 1280, h=.25 or .125 and dt=h/4.

Use u=t−ξ/c, w=t+ξ/c and ρ=1+bF(cu−96). The continuum linearized equation for each internal mode is 4∂u∂w q + m²ρ²q=0. [R1219](../../round1219/wave/report.md) sets U′(u)=ρ² with U=u before the pulse. The free coordinates are T=(U+w)/2, X=c(w−U)/2. Follow X=0, so T=t+ξ/c and dξ/dt=c(ρ²−1)/(ρ²+1). Integrating the incident profile gives the final displacement and time offset

    ξ* = 32 [b + (181/462)b²],     T − t = ξ*/c.

This calculation assumes matching data before the pulse. The initial Gaussian at the leading edge is exp(−32) times peak. The coordinate change is flat in 1+1 dimensions. The timing prediction uses a common speed and a known pulse.

[Both projections](combined.cpp) sample the same prescribed path, verified against the R1221 records. Average the local field against each conjugate mode, take negative unwrapped phase relative to launch and invert the matching r=1 mixed rest phase from t=0 through 352. Compare every .25-spaced endpoint pair separated by at least 32 predicted units. Divide discrepancies by predicted duration. The [protocol](protocol.md) specifies a 500 ppm threshold individually and between clocks, independently of the .05 endpoint offset, .25 displacement and 50% retention tests.

## Primary results

Fine-grid age offsets at laboratory time 240 and largest absolute interval discrepancies in ppm. The individual columns take the larger peak of the two readings. Post-passage covers 200–256. The full record covers 0–256.

| Scale | r | Expected | Ordinary | Central | Full individual | Full pair | Post individual | Post pair |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| A/16 | .8 | −6.051762 | −6.052355 | −6.052355 | 23.86 | 8.26 | 3.03 | .20 |
| A/16 | 1.25 | 9.011732 | 9.012818 | 9.012827 | 29.48 | 8.04 | 5.31 | .32 |
| A | .8 | −6.051762 | −6.208777 | −6.209154 | 2899.08 | 143.09 | 803.47 | 30.71 |
| A | 1.25 | 9.011732 | 9.303371 | 9.303665 | 3972.00 | 144.31 | 1409.08 | 28.54 |

All weak intervals pass timing, 399,143 and 406,649 overlapping intervals respectively. At full amplitude **each** clock misses all 4,753 post-passage intervals by at least 735 ppm. Peak error in the common mean field relative to the prescribed profile reaches .0321 at full amplitude versus .000125 or less at weak amplitude on the fine grid. Relative signal magnitudes exceed .391 across every native record including rest, and sampled phase steps are positive and below π. Mesh refinement changes no gate decision. The coarse peak weak individual discrepancy is 48.99 ppm. Relative energy drift stays below 2×10⁻⁹ in native pulse runs and 5.3×10⁻⁹ including rest. Scores (`scores.csv`) include all meshes and signs.

## Localization and a separate continuum calculation

Subtract the common kinetic and common spatial gradient energies before computing the packet centroid and the fraction within 24 of the **prescribed** path. This excludes the large neutral pulse but retains the full on-site and compensated bond energies. At A/16 and h=.125 the two centroids at 240 are −5.95108 and 9.11050 versus predicted path positions −5.89853 and 8.78355. The higher pulse misses the position criterion. The fitted centroid velocities over 200–256 are .00500c and −.01683c. First crossings (`verify.csv`) below half retention occur at 246.75 and 229.5. Retention at 256 is .485 and .460. Full amplitude raises the fractions to .505 and .477, with only the lower pulse passing localization. No native case passes every criterion.

After observing the coarse discrepancy, [dispersion.py](dispersion.py) calculated the entire linear packet independently. For each m, integrate over nonnegative k the product

    exp(−12²k²/2) cos(kX) [cos(ωT) − i(m/ω)sin(ωT)],   ω²=m²+c²k².

Evaluate X and T at every spatial position. Differentiate by the chain rule and sum |q_t|²+c²|q_ξ|²+m²ρ²|q|² over modes. Common normalization cancels. Integrate on −400≤ξ<400 at h=.125 using 256 frequency samples below .8. Changing to 320 samples and h=.25 shifts centroids by less than 10⁻⁷. The field tails still encounter the pulse after it passes the detector. The calculated centroids (`dispersion.csv`) at 240 are −5.95123 and 9.11160. Across 14 comparisons from 200 through 256, centroid and retention errors stay below .00111 and .000073. Replacing the central frequency (`transfer.csv`) by the R1221 second harmonic reproduces those archived weak centroids within .00117 and retention within .000127. The timing detector tracks a coordinate of the waveform. An extended energy distribution has a different centroid.

## Sensitivity to the group and the reference state

The coarse commuting control changes Y to z↦z+1, keeping the launch, projections and detector fixed, and recalibrates in its own rest run. The former central mode now spans three distinct squared masses .172746, .345492 and .625 with squared projection weights .66518, .31065 and .02418. At A/16 its mean projected rest phase rate through 352 changes from .36143 to .41622. The largest fraction of nonconstant detector variance outside the two modes and their conjugates in a pulse run rises from .00000191 to .482. Yet the commuting control passes weak timing within 51 ppm and both localization tests at A/16. Linear coordinate transfer works for superposed masses too. This comparison changes the spectrum and cannot identify the group from calibrated timing.

Finally, an exploratory measured-field comparison (`measured.csv`) follows R1219. Match the integral of the measured mean field times √(1−velocity²/B) along the prescribed path to the integral of the measured resting mean at zero velocity. Invert the latter to predict age and keep the original interval list. Full-amplitude peak errors on the fine grid fall to 241.85 and 240.02 ppm, and post-passage peaks to 41.43 and 49.76 ppm. The matched means predict offsets −6.2119 and 9.3073. Replacing both means by root mean square fields gives similar results. Using only the moving integral produces peaks above 30,000 ppm. The matched comparison uses two measured histories, including the field generated by each packet. It supplies evidence of a shared response in these states and leaves the incident-only prediction falsified at full amplitude. The same adjustment also passes in the commuting control.

Run `sh replay.sh` here using the repository Python environment or set PY to a NumPy/SciPy interpreter. Move data/ aside to rerun the 18 integrations on two CPU workers. The [frozen files](freeze.sha256) cover the protocol, generated dynamics, launch and original R1221 scorer. [Adaptation](adapt.py) adds the graph flag, calibration guard and diagnostics. Replay log (`replay.log`) includes the amplitude and graph checks. The measured-field and spatial analyses were exploratory.
