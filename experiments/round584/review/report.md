# R584 review — stability, calibration and dimension evidence

Read-only snapshot 2026-12-15 15:31 Singapore time. Remote compact scores are in cloudml2.txt, cloudml3.txt and grid.txt. Files being written by more than one process are excluded. In grid.txt each source ends with its one-based block number. An asterisk denotes the no-attraction control. C is the mean squared charge density divided by squared mean density, averaged over the last fifth of the available trace.

## Matter and localization

R420 full-grid noise runs form d=3 clumps with late C about 4.74–5.52 at rho=10^-3 and 16.3–20.0 at rho=10^-4. The d=3 no-attraction control remains C about 1.7–2.0. d=4 reaches C about 86–87 at rho=10^-4 and 28 at rho=10^-3, while the d=4 no-attraction control is about 1.95. These are formation signals, not asymptotic bound-state proofs.

Long d=3 radial perturbations keep J≈38 at C≈28 and J≈56 at C≈162. J≈135 is still evolving at t=3770, with late C≈25 and mean charge fraction 0.516 inside radius 30 at the density peak. High-J relaxation is unresolved.

The d=4 potential-well control gives a threshold. J=2200 survives at ybg=1 with peak amplitude squared .178 and C≈717, while ybg=.8 weakens and ybg=.6/.5 gives late squared peaks .015/.008. Periodic refocusing prevents a sharp survival classification. J=6000 survives ybg=.6 with amplitude squared .066 and C≈36. These tests do not demonstrate cosmological wells.

R477 .39459 weak-noise runs reach 10x transverse RMS at t=12080, or 12470 at dt=.1, while E50 stays above .993. At .407/.412 weak noise does not grow. The fitted pure growth is .001059 over [12000,14500), or .001024 at half dt. Reducing the initial transverse seed tenfold delays crossing 10⁻⁵ by 2170 versus ln(10)/.001059 ≈ 2174. A separate mixed odd mode at .0000247 would experience only .44 e-fold in 18000.

## Localization versus clock calibration

R492 mixed .39459 runs give local/vector phase errors .039–.041/.016–.019 rad through 18000, with orientation overlap .99996. N160 gives .0257/.0143. Mixed .407 N96 reaches 1.013/1.038 rad, while N160 remains .048/.031 through t=14000. At t=13000, equal-duration N96/N160 local maxima are .753/.0481. Moving the calibration to 1000–1998 changes these to 2.48/.100, and to 2000–2998 gives 2.59/.132. Both volume and calibration matter. See timing.txt. Pure .39459 reaches 3.55/5.10 rad despite E50 about .994. A core can retain radial energy while losing a coherent internal clock.

R477 wide N320 runs preserve E50 .996 at .39459 and .992 at .407 through 30000. This supports localization for the selected pin and preparation, while separating it from internal stability.

R420 reduced 15-field data are closed for y-uniform initial data, with lifted y-residue amplitudes below about 10^-13. This does not prove stability of the full 125-field branch. The earlier conditional d=3 selection rests on the conjunction of finite-energy exterior, small-charge branch and first-order orbital stability. It does not derive three-dimensional space.

## Queue isolation audit

At 15:31, fm_d4p2.txt inode 29596519 was open by PIDs 172616 and 174001, both d=4 form processes. Exclude its interleaved records. q2 and q2b both append tr_x.txt and truncate pt_in2.txt and pt_out2.txt. q4 will truncate the earlier q3b pr_orbit.txt, and chain3 can do the same. q4, q3b and chain4 target pr_d4pair.txt and cg_d4pair{2200,3000}.bin. Chain2 can replace pt_long.txt, pt_amp.txt, tr_4.txt, tr_5.txt and bg_b3x.txt. After the initial queue each of the three chains runs b3x and low three times each. Their text names vary by GPU and loop, but the cgb and cgl binary names repeat with the same seeds. These are low-value exact repeats. The local and remote scripts were compared by SHA256. Only q2, q2b, q3b, q4, q4b and the three chain waiters were observed here. Do not assume q3 is running.

For non-destructive isolation, archive closed outputs under fresh names before another writer opens them, including inode, times, checksums, expected headers and run parameters. For future launches give every attempt a separate directory and redirect both text and cgfile paths there. The child scripts hard-code their working directory, so outer redirection alone is insufficient. For any overlapping writers, exclude the output even after exit unless independent snapshots establish provenance. Mixed logs cannot be repaired by checking the last header. No process or queue changed in this review.
