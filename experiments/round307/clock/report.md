# Reading a transported clock at an unknown offset

This standalone replay scores four active three-dimensional simulations on a torus of side 50, with spacing and time step .05 and 1,000³ visible sites. The R209 boosted spectrum deliberately uses a Lorentz transformation, while the translated spectrum uses a constant momentum shift. One stationary record calibrates the clock. Nine passive sensor placements see the same individual wave. They are different measurements of the same simulation.

## Why a single site matters

The graph transports a counter around a signed X,Y rectangle by the area modulo five. The second character measures the angle 4π times that area divided by five. A tile combines complex readings transported along specified edge paths. If the sensor is shifted by one site in Y, an X-then-Y path can make the five columns almost cancel. A pilot reading compares the power of five possible phase and transverse-amplitude corrections. It chooses the strongest template before the timing interval. In the ideal slow-envelope limit only the correct template survives the sum of fifth roots of unity. The actual pipeline uses the pilot once, estimates a position and speed, then follows a fixed line. Neither its velocity nor its transverse displacement is supplied.

The blind template matched all 27 expected Y residues across three moving records. For the .35 boosted clock a one-site Y displacement reduced the uncorrected X-then-Y signal to .0000357 of the best pilot RMS. Calibration then failed on that uncorrected channel. The selected template passed the timing criterion. A single-site reading and the reverse path order were also successful on many cases. The cancellation problem belongs to a particular detector geometry.

## What passed

Every primary test requires a timelike, monotone measurement, terminal delay within 5% of the local path prediction, maximum age error below 1% of total path time, and more than half of canonical intensity and signed charge in each radius-four sphere for both moving and stationary records at all 100 samples. A separate signal cut requires at least .1 of the best pilot RMS. The stronger history check applies the 5% delay threshold to every positive elapsed time.

| Preparation | Centered calibration passes | Center delay ratio | Center checks | Far checks |
|---|---:|---:|---:|---:|
| Boost .20 | 8/9 | 1.01628 | 97/99 | 22/99 |
| Boost .35 | 9/9 | 1.01602 | 98/99 | 34/99 |
| Translation .35 | 0/9 | 1.14438 | 0/99 | 0/99 |

At the far detector the transverse displacement is one physical unit. With a stationary reference taken at that same displacement, the two boosted waveforms pass 97 and 98 relative checks respectively. This privileged calibration can convey the transverse profile. An independent free stationary reference at d4 L60 gives 17/18 successful boosted placements with its center library. The d8 L120 and d2 L90 external libraries give none. Those references change multiple physical and numerical conditions together. These experiments measure sensitivity to calibration and placement. They do not establish an autonomous clock or derive Lorentz symmetry.

## Replay and limitations

Run `sh replay.sh scores` inside the portable subfolder with standard Python 3. The replay verifies SHA-256 digests and regenerates results.json and gauge.json offline. It includes all eight first-aperture channels on the moving and stationary recordings, without selecting a template in advance. For later samples it stores the required field values at the two bracketing mesh locations for each candidate line. Stationary records include the neighboring derivative stencil. Sphere scores store the corresponding sampled center index and both fractions. The program recomputes the line and verifies each sphere index before use. This sparse release supports the specified receiver rules. It cannot test arbitrary trajectories, regenerate the full wave or resample spheres. The independent stationary library curves enter as recorded calibration inputs. The scoring code was checked against all reported corresponding values from the full aperture arrays.

The synthetic raw-residue control verifies gauge covariance and rectangle phases over 6,075 ordered pairs of paths. It is separate from the direct GPU simulation, which evolves an invariant mean-plus-harmonic sector. The [sensor design](portable/protocol.md) and [withheld calibrations](portable/withheld.md) describe the full family. [The volume extension](protocol.md) selects this four-case test. The common-axis setup, spatial aperture, coherent access to the second harmonic, stationary library and synchronized sampling are assumptions.


## Full acquisition

The first two transfers completed remotely. The first local postprocessor incorrectly treated an absolute output path as a previously available reference, then tried to read a nonexistent relative file. The recovery step validated both transferred arrays, compared the bytes with the incoming records and completed the two remaining cases. The failed path handling affected file naming and delayed launch. The numerical records were retained unchanged. In the full project run `python3 score.py` here to rescore raw arrays, or `python3 bundle.py` to rebuild the compact samples. The acquisition source is shared with R209/moving/blind and the recovery tools in R306/clock. Hardware acquisition requires authorized access and is separate from score replay.
