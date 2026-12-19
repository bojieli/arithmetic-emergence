# R175. Can one receiver stay concentrated through both products?

**A stationary, initially extended clock can retain a majority of its signed charge and projected intensity within four axial units of the origin while the two products are read.** For the ten full held-out launches, both channels decoded correctly at 29.4 and 38.4. The majority disappeared by 39.8 in all ten. The same concentration occurs in free evolution, so the result establishes transient focusing. Nothing in this test requires a self-bound particle.

## Design and assumptions

Keep the R170 nonlinear equation, periodic axial length 120, step 0.025 in time and space, five-state transverse tile, ε=1/8, and γ=.032. One operand pulse at −30 encodes a, two opposing pulses at +30 and +38.8 encode b and v. Each is a compact cos¹⁶ launch of radius 2.5, amplitude 3 with independent random phase, and axial carrier index 0, 1, 2 respectively in the counter first harmonic. The field evolves continuously. No reset, trigger search or agreement filtering occurs. Random displacement signs of amplitude 10⁻¹¹/ε enter the rescaled field once.

Change the initial clock. Let c≈1.099509, K=.20890894205034952, δ=2π/5, η=1+.04(.2 log(84.79318771573914)−.8), H=[(1+1/η)/2]² and B=H(1+η²)/2. In the free long-wave approximation,

    c² = B(1+K),  m² = BK(2−2 cos δ)
    ω(k) = √(m²+c²k²),  v_g = c²k/ω,   ω″ = c²m²/ω³
    Y = X + v_g 30/c,   f = cos²(πY/(2R)) for |Y|<R, zero elsewhere
    χ = −1/(F ω″)
    u = A exp[i(kY+χY²/2)] f
    p = A exp[i(kY+χY²/2)] [−v_g f′ − i(ω+v_g χY)f]/H.

The derivative of group velocity across the launch is approximately ω″χ = −1/F. This cancels the leading spread in ray positions at elapsed time F. Dispersion beyond this order and the finite envelope determine actual concentration. Multiply by the transverse eigenmode exp[2iδ(z−xy)] weighted by 1 for y=0 and (√5−1)/4 elsewhere. Use real parts and smooth both slices 24 times by a centered five-point average. The extra support of 1.2 is included in the disjoint-launch constraint |v_g|30/c + R + 1.2 < 27.5.

At each site the clock charge density is the sum over transverse coordinates of −Im(conj(u₂)p₂), where subscripts denote the counter second harmonic. Intensity is the squared modulus of the projected field on the chosen eigenmode. Divide each integral in |X|≤4 by its own full-period total. The origin is fixed. Signed charge need not define a positive measure. Projected intensity excludes other modes. Neither fraction reports localized total energy.

## Choice before fresh tests

Free discrete evolution of the isolated clock mode scanned 57 choices. The objective was the minimum of both fractions across 29.4, 37.4, 38.4, 38.5 and 38.6. For k=.10, .075, .05, .025 and 0 the best tested minima were .39759, .42872, .45995, .49109 and .52060 respectively. This finite scan provides no global optimality claim. The original moving k=.10 clock starts six units to the left. At k=0 a broader envelope fits between the senders and its center remains at the origin.

Nonlinear training compared k=.01, R=25.5 with k=0, R=26.2, both F=34 and A=.15, on (2,1,2) and (1,0,0). The slow case fell below half at 38.9. The stationary case survived through 39.5. The late mean at 38.5 failed on (1,0,0) in both cases. Therefore the fixed common sample was moved to 38.4 before any held-out trajectories. The earlier separate schedule was retained too. See hold.md and held.py for predictions and fixed sample list. Checksums document plan contents without independent timestamping.

## Receiver and test results

The final receiver requires known time and origin, instantaneous transverse aggregation, and local reference waves. For each slot ℓ=1,2 demodulate projected clock intensity or counter mean at axial index ℓ using 18 iterations of a centered five-point kernel. Call the result Z. Obtain A₀ and Bℓ from the counter first harmonic at axial indices 0 and ℓ. Read

    φ = 2 arg(Z A₀ conj(Bℓ))/δ
    answer = 3 round(φ) mod 5.

Abstain if either reference is ≤10⁻⁶. Mean requires |Z|>10⁻¹². Clock requires filtered power E>10⁻⁶ and |Z|/E>1.024×10⁻⁹. Exact normalizations are in read.inc. Labels 0 through 4 represent products, 5 an abstention. The channels share references. Their errors can be correlated.

Ten fresh triples balance each input marginal twice. Eight further trials test missing a, missing v, missing b and γ=0 on two triples each. At 29.4 and 38.4 all 20 active answers per channel were correct, as were the four valid control answers and twelve control abstentions per channel. The minimum distances from rounding boundaries on full cases were .270 bins for clock and .433 for mean. The weakest clock was 2.716 times threshold. The separate schedule also passed on all trajectories, with mean at 29.4 and 37.4, clock at 29.4 and each of 38.4, 38.5, 38.6.

At 37.4 the clock abstained on all four full cases with v=2 or 3 as predicted. The omission case ctl02 with v=3 emitted correctly at 1.039×10⁻⁹, slightly above threshold. The abstention prediction failed to generalize to this control. Different phases and pulse content prevent attribution to a single cause. At 38.5 the mean gave 4 instead of 0 on full5. There was no averaging over times to avoid these failures.

The worst fraction over all 18 held-out trials was .63437 at 29.4, .52102 at 38.4 and .51810 at 38.6, within .00250 of the free minimum for the five-point schedule. The detector uses ±.9 axial units. Assuming simultaneous transverse aggregation, transmission at speed c and no processing delay, the first tenth-grid times after collection are 30.3 and 39.3, or 39.5 for a final sample at 38.6. Worst fractions there were .62685, .50759 and .50445. Both fractions exceeded half on every sampled tenth from 29.4 through 39.5 inclusive. A physical collector was not evolved. Relative total charge drift from 26 was below 2×10⁻¹⁴. For full2, the sole extended run, the two fractions fell to .435 and .438 at 45 and .306 and .310 at 60. The finite periodic domain limits late-time interpretation.

The stationary launch increases signed charge from 50.01354 to 65.86314. A paired intervention on the two training triples reduced the amplitude by √(50.01354/65.86314), preserving both schedules and changing the nine measured pairs of fractions by at most .000012. At 38.4 the original moving launch attained only .37584 on the smaller measure versus .52101 with equal charge. Energy, width, chirp and center were not jointly matched. These tests concern one extended stationary mode in a periodic tiled model.

## Challenge and replay

After the main evaluation, a targeted panel kept b=v=0, tested each a twice and generated ten fresh phase and displacement draws. Both prespecified schedules passed 10/10. At 38.4 the worst clock and mean rounding margins were .286 and .428 bins. At 38.5 the mean was wrong on 8/10 while the clock remained correct. At 38.6 the mean recovered in all ten. Thus robust concentration alone gives no reliable criterion for the phase of the mean. This finite stress test targets a zero-product subset. Generalization over every triple or unknown time offsets remains open.

Run `sh replay.sh scores` to verify archived file hashes and recompute results. Use `sh replay.sh` in a copy for a fresh serial recomputation with Python 3, C++17 and shasum. Floating-point and compression differences can change file hashes across systems. The bundled send.cpp suffices. build.py only records how to derive it from the earlier R170 source. Each gzip contains JSON with launch vector, [k,R,F] and tenth-grid measurement rows from read.inc. For matched runs the amplitude is specified in matched.py. Read summary.log and results.json for full, training and paired evaluations. In challenge.log the five two-digit columns give clock then mean labels at 29.4, 37.4, 38.4, 38.5 and 38.6, followed by the two late 38.4 phase margins and minimum fraction over 29.4 through 39.5. Plans are screen.md, train.md, hold.md, matched.md and phase.md.
