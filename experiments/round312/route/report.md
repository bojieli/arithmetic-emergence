# R312. A directional predecessor resolves the antipodal flux ambiguity

## Question

At side 80 the source and detector for the neutral pulse are antipodal in W. Reflection cancels the net axial flux of a source-free standing preparation. Does a signed change to the predecessor resolve the two routes, and does an inward response survive?

## Preparation and observables

In model.cu the charged amplitude .05 source evolves from time zero with the R250 projected coupling γ=.032. At time 40 inject a tapered Gaussian beam of longitudinal width 3 and transverse width 6 at (16,0,−20), carrier 1. Repeat with signs ±.0002, subtract and normalize by .0004 and the free period-four factor. Use the same beam without the source as a control. The change from standing launch to either direction σ is entirely in the predecessor, using the free phase and group velocity in protocol.md.

At W=20 integrate over the full transverse plane and the specified arrival gate. Define τ as the centered time derivative divided by bare long-wave speed, and x,y,w as centered spatial derivatives of the normalized pulse. Use

    F = −Σ τw,    D± = Σ (τ∓w)²/4,
    θ = Σ wx / Σ[(τ²+w²−x²−y²)/2],
    η = −Σ τx / F,    Δ = −Σ Xτw / F.

For directed propagation report the source-induced differences of σθ, ση and Δ. A negative number means inward at X=16. The two characteristic powers give a local direction diagnostic rather than a projection onto exact free eigenmodes. Reject the signed measures for |F|/(D+ + D−)≤.1.

## Outcome

The standing vacuum ratio was 3.81×10⁻¹⁷ in the primary gate at d=2. With the source on it was 1.91×10⁻⁷ and even changed sign at the narrowest gate. Both are rejected. The directional vacuum ratios were ±.9993285 at d=2 and ±.9992197 at d=3. The active ratios differ by less than two parts in ten million in that gate. Mirror and closure checks passed at 10⁻⁹, with maximum normalized closure error under 4×10⁻¹⁶.

For the route through W=0 the d=2 stress and energy-flow angle changes were −1.6635 and −1.6831 microradians and the centroid moved −39.402 millionths of a model length. The reverse route gave −.3961, −.4014 and −18.677 in the same units. At d=3 the two triplets were (−1.5956, −1.6272, −37.006) and (−.3715, −.3789, −17.533). All gates kept the same signs and ordering. Every measured Y response was below 5.2×10⁻⁷ of its corresponding X magnitude. Direct weighting by the dominant D± gave centroid changes within .013 millionths of the signed-flux estimates in the primary gate.

The side-120 d=2 forward launch gave −2.4332, −2.4189 and −56.301. Against the earlier side-120 standing data, the directional stress ratio is .99893 and the centroid ratio 1.01534. Changing side 120 to 80 at fixed d=2 retained only 68.36% of the forward angle and 69.98% of the centroid magnitude. By comparison, on side 80 the d=2 values exceed the d=3 magnitudes by 4.25% and 6.47%.

## Interpretation and limits

Controlling initial propagation direction resolves the singular normalization. It does not isolate the source from periodic images. The large side dependence survives despite high directional purity. The reverse path is also affected by the evolving source and the periodic geometry. There is no side-120 d=3 trial here, and these results cannot establish continuum convergence or a universal gravitational metric.

Run sh replay.sh to verify hashes and reprocess all binary records with standard Python. scores.txt gives raw angles before direction correction, with NaN marking deliberate rejection. summary.txt includes the oriented values. standing120.json contains the earlier R260 comparison, which is not resimulated. For a new CUDA run in a scratch directory use the first output line of python3 config.py d2 for SIDE, REF and GAMMA0, compile model.cu with nvcc -O3 -arch=native -DSIDE=800 -DREF=2 -DGAMMA0=.032 -o model and pipe the remaining config output to ./model, saving binary stdout and stderr as d2.bin and d2.log. Repeat with the parameters for d3 and wide. These full runs require substantial GPU and host memory. Archived launch.sh and queue.sh document the original cluster context and are unnecessary for score replay.
