# When a moving tag becomes unreadable, where has the information gone?

**The arithmetic graph sent the carrier and the tag in different directions. The flat graph kept the tag with the carrier, and the earlier detector failed to read it.** A change of readout recovered both signs on every held-out sample in four previously unsuccessful flat-graph recordings.

## Testing the location of a difference

The model has three periodic base coordinates X, Y and W, and five internal residues. At each site one real number obeys the same six-neighbor nonlinear wave equation, advanced in steps of 0.2.

    next = 2u − previous + 0.04 [sum(neighbors) − 7u + 0.1u log(max(u²,10⁻¹⁰⁰))]

A localized oscillating pulse carries a much smaller modulation over the residues. Changing the sign of the modulation encodes one bit. On the arithmetic graph a positive Y step also adds x to the residue modulo five, so an X–Y rectangle of sides a and b shifts the residue by ab up to orientation. W commutes with both. On a connected flat graph a distant Y seam advances the residue by one independently of x. An irregular control shifts by one in columns where x is nonzero modulo five. A fourth test adapts the initial shape to the flat graph. The other three use identical initial fields. The explicit launch follows ../../round49/direction/preregistration.md, and the common formula is in ../../round47/carrier/report.md.

We launched paired fields with opposite signs ±0.005 and the same carrier, each moving along W, X or the equal X–W diagonal. At every site compute the differences between the two fields and their centered velocities. Subtract the residue mean of each difference, square and sum. This measures how much the internal state differs when just the input sign changes. It excludes changes common to all residues. The diagnostic uses two simulations. An observer reading a single bit has access to only one simulation.

Compare the share of that difference within five sites of three locations. The first is the midpoint of the two independently tracked energy centers. The others are the starting position and the projection of the moving center onto the W axis. The entries below are medians of instantaneous fractions over times 121–239. Regions may coincide or overlap, so these columns do not form a partition.

| Arithmetic launch | Moving core | Start | W projection |
|---|---:|---:|---:|
| W at .30 | .954 | .00015 | .954 |
| X at .30 | 1.05 × 10⁻⁷ | .902 | .902 |
| Diagonal at .30 | 1.10 × 10⁻⁵ | .00015 | .789 |
| W at .47 | .906 | .00115 | .906 |
| X at .47 | 1.37 × 10⁻¹¹ | .652 | .652 |
| Diagonal at .47 | 4.95 × 10⁻⁹ | .00215 | .868 |

For the diagonal .30 launch the difference near the moving center also fell to 1.19 × 10⁻⁵ of its initial whole-box value. The total difference across the graph remained about 1.09 times its initial value. Thus the small moving fraction is explained by separation. The W projection follows the carrier's W motion while omitting its X motion. The results support directional confinement in this particular preparation. They do not prove impossibility of transverse transport in every internal state.

## Reading one field

Let C be the unwrapped carrier phase at its energy center. The tag signal D is the complex first Fourier coefficient over residues interpolated at this same center and divided by the nominal unsigned amplitude. Use three consecutive samples to form

    A(t) = [D(t) + (D(t+1) − D(t−1)) / (2i sin 1.3)] / 2.

The filter suppresses a component rotating in the opposite sense at the chosen reference frequency. The measurement requires one later sample. Each reader calibrates only on an independent stationary +0.01 field.

* The fixed-offset reader predicts C(t) + δ, using the average relative phase at rest over 20–60.
* The frequency-ratio reader predicts α C(t) + β, using the fitted relation between the two unwrapped resting phases over 1–60.

The sign of the projection of A onto the prediction is the decoded bit. Each reader is scored separately. A pass requires at least 99% correct and at least 95% with signed projected amplitude above 0.25 for each sign. Samples repeat a single bit. They are correlated observations.

| Graph and preparation | Contrast retained | Fixed-offset pass | Frequency-ratio pass |
|---|---:|---:|---:|
| Arithmetic, magnetic | 2/6 | 0/6 | 2/6 |
| Connected flat, magnetic | 6/6 | 6/6 | 0/6 |
| Irregular, magnetic | 4/6 | 5/6 | 0/6 |
| Connected flat, ordinary | 6/6 | 6/6 | 0/6 |

The arithmetic W reader recovered both signs at all 119 times for each speed. Its stationary frequency ratio was 1.25706, and the mean unit phasor of the relative phase had magnitude 0.031. The flat ordinary relative phase was much more stable, with mean phasor magnitude 0.991. The fixed-offset reader recovered both signs at all 119 times in every tested flat case. The contrast can grow sharply on these graphs. For example, on flat ordinary W at .30 its median whole-box value reached 152 times the initial value. The measurements track information about the sign, without implying conservation of the modulation or independence of two clocks.

## Larger boxes and replay of the exact failures

All six planned repeats at .30 on the arithmetic and ordinary flat graphs agreed in contrast class and reader decisions when the periods increased from 160 × 40 × 160 to 240 × 60 × 240. The change in median moving-core fraction was below 0.000019. This checks some periodic-boundary sensitivity at fixed lattice spacing.

In a separate retrospective test, replay.py applied the same stationary coefficients to the saved round 49 trajectories, with no new moving fit. The previous forecast had failed on all four ordinary flat validation cases. All four yielded 299/299 correct readings per sign over times 61–359 with the fixed-offset rule. The original unfiltered test also sampled time 360, which lacks a subsequent filter sample. These runs already passed a separate exploratory clock check using the three-sample filter. A fixed relative phase can encode a sign while supplying little evidence for a second independent clock. The arithmetic multiplication rule is unnecessary for carrying a bit and oscillation together under these conditions.

## Reproduction

The local prospective record and hash are in preregistration.md and preregistration.sha256. The outcome counts use the frozen criteria there. This is a timestamped coordination record in the research workflow, with no external registry. The additional round 49 replay is exploratory. Periodic domains, preparation, tracker, time step and stationary reference are supplied. The results concern the simulated equations.

    shasum -a 256 -c preregistration.sha256
    python3 run.py
    python3 replay.py

For GPU regeneration, run python3 launch.py test, python3 launch.py larger and python3 launch.py calibration before the local commands. These use cloudml GPU 0, CUDA 13.1 and a unique temporary build directory. The additional stationary replay through time 61 supplies the endpoint needed by the centered filter at t = 60. The analysis checks that its first 61 samples exactly equal the earlier stationary history.

Raw columns are periods x,y,w, graph index, direction index, speed, signed amplitude, time, X and W centers, total energy weight, internal weight, energy and internal fractions in the moving core, carrier phase, carrier amplitude, tag phase, unsigned-normalized tag amplitude, full and internal paired contrast, full and internal paired core contrast, internal contrast at the origin, and internal contrast on the W projection. The last six columns repeat for the two signs and are zero placeholders for stationary single-field calibration. Graph indices 0–3 follow the second table, direction indices 0–2 mean W, X and diagonal. The analysis saves every case in results.json and replay.json.
