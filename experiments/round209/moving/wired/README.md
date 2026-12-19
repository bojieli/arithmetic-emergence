# A clock read through a finite-speed array

Can the observer wait for its sensor signals and still predict a useful clock path? In this free 3D simulation the answer is yes, given a preinstalled array of parallel wires, a known axis and a calibrated stationary waveform. Neither the nominal speed nor a global center is sent to the observer. The boosted initial spectrum explicitly uses a Lorentz transformation.

## Data flow

At each sensor project five counter values to the second harmonic using the known gauge. The path estimate uses displacement only. A fourth-order centered difference of five samples supplies the time derivative. The pilot uses readings from 27.0 through 27.4. At d=8, L=120 the primary search radius is 2.85 and a further .05 covers the axial derivative. The transverse tile can add .10 to the distance to the origin. One hop per step gives wire speed 1, below model speed 1.09951. The final pilot sample therefore arrives by 30.4. At that time the origin selects a line without knowing the speed or reading future field data.

Sensors stream independently of that choice. The first clock reading at 30.4 uses temporal neighbors through 30.6 for the initial age registration. It is delivered by 33.6. The constant output lag of 3.2 delivers the final reading from 39.3 by 42.5. The [registration](register.md) uses a stationary library covering 27.2 through 41.8 and a pair of gain-independent phase and envelope derivatives. Neither of the two moving initial age labels is an estimator input. The array has 5,825 sites, 29,125 simultaneous real counter readings and 353,280 wire hops for independent per-site complex samples per snapshot. The pilot and timing windows use 97 snapshots. Local computation time and bandwidth contention are ignored.

## Findings

The first timing window uses 90 samples, giving 89 positive durations over 8.9 units. The second uses a larger aperture and starts at 31.4 for 79 positive durations. The ratio compares measured delay with predicted delay along the line that the pilot inferred. A relative check passes within 5% of unity.

| Preparation | Nominal speed | First ratio | First checks | Later ratio | Later checks |
|---|---:|---:|---:|---:|---:|
| Boost | .20 | 1.00423 | 89/89 | 1.00505 | 79/79 |
| Boost | .35 | 1.00361 | 89/89 | 1.00236 | 79/79 |
| Translation | .20 | 1.09757 | 0/89 | .98309 | 14/79 |
| Translation | .35 | 1.10410 | 0/89 | 1.02180 | 8/79 |

The later window gives plausible terminal readings even for simple translations. Their histories expose the problem. All-zero and alternating counter-uniform raw controls give exactly zero projected signal. The stationary launch is rejected as a moving clock. A synthetic nonzero harmonic also checks the projection sign. The large-wave data use stored projected samples. The raw five-counter controls are analytic synthetic signals, not independent five-counter simulations.

[The separate spatial reconstruction](inventory.md) counts unprojected intensity and signed charge at all 321 possible axial sphere centers within ±4, at all 100 original observation times. Each wired straight path preserves more than .5548 of both fractions including its matched stationary reference. Even the fitted curves in the sibling study remain enclosed. Enclosure therefore cannot identify the correct path. A sphere permanently centered at the origin does fail the threshold on boosted .35, with a minimum near .4934.

The construction is a read-only external apparatus with synchronized sampling. Its calculations replay existing free wave data under explicit signal-travel bounds. It does not show a moving receiver, a low-bandwidth realization, backreaction or the spontaneous emergence of the instrumentation.

Run `python3 verify.py` with the sibling `checks` folder present. The script verifies both archives, reconstructs the pilot, checks raw blanks and a positive control, performs registration and timing, and rescores the stored axial inventories. No network or third-party packages are needed. It does not re-run field propagation.
