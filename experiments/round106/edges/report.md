# A finite plate boundary produced the late zero signal

The B-only trials contain no A operand. Every product declaration is therefore false. In R105 a 40-bit detector at threshold 10⁻⁹ announced zero at lag 107 in every such eight-hop trial. **Moving the y boundary moved that alarm, and removing the y boundary eliminated it.**

We retained the entire N400 source, carrier, detector and trajectory length. B was written once on w = −40. The readout projects along y by sampling multiples of five. Each geometry has 40 cases, one for each combination of phase and B label. Lags are measured relative to two ticks after B, the nominal A time.

* Reducing the y half-width from 155 to 105 moved all 40 alarms from lag 107 to 65.
* Increasing it to 180 delayed all 40 to lag 131.
* Filling the full periodic y direction removed all 40 alarms. The maximum projected magnitude was below 1.08 × 10⁻¹¹.
* Filling the entire x direction at the original y half-width left all 40 alarms at lag 107.

The higher 32-bit 10⁻⁸ cutoff showed the same pattern, with median lags 69, 115 and 140 for y half-widths 105, 155 and 180 respectively. The R105 mean gate stayed unset in all 160 new records. The absence of false detections with a full y plate alone cannot establish correct multiplication for two active inputs.

The first differing raw reading appeared 39–44 updates after B for the shortest y plate, 70–75 for either y extension and 67–74 for the x extension. Every change occurred after the corresponding path bound of 25 or 35 updates. All force-window flags were clear.

These comparisons isolate a dependence on the boundary of the written input along the readout axis. The R105 doubled cover separately varied the periodic copies of that input. Neither test varies the periodic source itself.

Run `python3 analyze.py` with the R105 horizon scripts and 40-400.bin available. For new acquisition run `sh launch.sh X Y` for the four half-width pairs in protocol.md. Files use the R105 240-frame layout restricted to 40 B-only trials.
