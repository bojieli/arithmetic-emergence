# R525. Can a diffuse cloud make a predictive clock?

R410 records charge-selected objects without local phase. R477 starts with prepared profiles. R481 and R490 give unpinned energy capture from diffuse radial Gaussians. R490/standing/timing.txt contains carrier histories for a single η=0 test, previously analyzed in local windows with frequencies around .405. Test its phase predictions retrospectively first, then rerun R490 initial conditions with new detectors. Use original dynamics, no prepared tail, 125 fields in y-independent comparison or y-active radial slice. Vary η from standing to circular W100 at E=18.24275. Primary h=2 dt=.2, absorber 600–1200. Check dt, h, and at least one long-range absorber. Include modest width changes at fixed E. No claim of unspecialized 3D or cosmological formation.

Clock is the k=2 cosine projection through the origin's neighborhood (r=10, x=0,y=0), descending zero crossings interpolated linearly from stride 2. Compare the coherent mean over y and x projected on the lowest cell basis, measuring three radii 10,30,50. The first primary window is t=10000–20000 train, then 20000–30000 test. Second window is 30000–40000 train, 40000–50000 test. Additionally report fixed rate from first window through 50000 and evaluate nonoverlapping 2000-unit calibration plus equally long forecast blocks. Fit a constant affine tick law to integer cycle counts. Require ≥.25 E50/E0 throughout test, all tick intervals within 20% of training median and minimum interpolated local per-cycle amplitude above .2 of training median. Pass if worst absolute predicted phase error below 1 radian and mean-rate error <.001 on held-out interval. Also compare strict 0.1 radian and looser one-cycle cutoffs. Keep carrier quality distinct from detection. Width observable is energy-weighted RMS radius within 100 smoothed over 20 time units. Fit training linear trend plus dominant sinusoid T∈[300,2500], extrapolate without changing slope, phase or amplitude. Require ≥4 cycles, train and test R²>.5 relative to their means and frequency shift <2% under independent refitting.

## Extension registered before generating disordered data

To probe how much timing is already built into the launch, replace the lowest eigenmode by three independent random directions in the 125-cell space orthogonal to the constant mode (seeds 101,102,103) with common Gaussian envelope W100, momenta zero and matched total E. Add two spatially varying directions per seed by mixing three directions with radial factors 1,cos(r/W),cos(2r/W), treating that as a second family. Also compare three random directions projected onto the full lowest positive eigenspace, leaving the angular orientation unspecified. Use the same h2 dt.2 setup and gates. Add readout with x=y=z=0 minus 125-field average at r10 for these nine runs and a matched η=0 launch. This is still a cloud at rest with one preferred radius, not a gas. Report failures as such, counting absent clocks in totals.

## Sensitivity

Since the standing r10 short-window peak is close to the nominal 1-radian cutoff, include a sweep through overlapping windows spaced by 500 with each half lasting 500,1000,2000,4000,8000,10000 and endpoints between 10000 and 50000. These windows are descriptive and statistically dependent. Assess transfer by applying the first standing W100 r10 calibration slope in each 2000 block to the corresponding block for the other clouds, re-fitting only a time origin on that target's training portion. Keep all gates unchanged and report own versus transferred score. Include fitted slopes of the separate cases to show where transfer can be expected.

## Exploratory coupling

Because short calibrations (<1000) work less often than 2000 windows, test if the observed width motion accounts for instantaneous rate. Estimate rate over 6 adjacent cycles and radius averaged over exactly that interval. Regress rate on radius plus intercept over 10000–20000, then measure variation explained in 20000–30000 without re-fitting any coefficient. This is conditional on measuring width in the holdout. Test a local substitute using log(mean peak-to-peak amplitude over those six cycles) and the same regression.

## Exploratory filter

Low101 and Low102 give strong elocal but intermittent raw local zero crossings. Test whether filtering preferentially recoverable ticks explains the difference. Use a causal symmetric-tap FIR with 101 samples at stride 2, kernel Hann(t) cos(.405(t−100)) through elapsed 200, fixed throughout, no future data. Report unshifted filtered events and same gates including training. Compare local counter cosine to one cell minus mean. This selects the previous low-mass band, so cannot by itself demonstrate a natural single-frequency readout.

## Checking the filter

The three random launches recover 23/30 short blocks at .405. As an exploratory control vary detector center by ±.010 and length to 100 or 400, recording mean calibrated frequencies. For a filter-only check, multiply the local signal by independent random signs in 400-unit segments, preserving source amplitudes and the actual E50 trace. Repeat with seeds 0…9. The null deliberately breaks long phase memory. This tests false passes from filter ringing on short segments, not spontaneous emergence against free coherent radiation.

## Excluding the lowest family

For seeds 101–103, project each initial random vector off the entire 14-dimensional lowest positive eigenspace and normalize to the same energy. Repeat the filtered forecast with exactly the same parameters. Compare power and usability. A low peak absent at t=0 can arise from nonlinear generation. Coarse-grid identification of the detailed process is limited by possible aliasing.

## Terminology correction before scoring high

The lowest positive k_z=2 family has m=.415627 and rank 14 including degenerate k_z=0 states. The 125-field slice also has a lighter k_z=1 family at .359436, rank 10. Earlier "lowest positive" in this protocol refers to the selected k_z=2 gap only. Add three more controls removing both families and the constant at t=0. Then the lowest initial mass is .53447.
