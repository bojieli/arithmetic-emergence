# The second harmonic accumulates twice the phase

The finite-grid prediction in R276 accounted for generation of the second harmonic and its propagation in vacuum. It missed the evolving mean experienced during that propagation. If the mean advances the fundamental phase by Φ, then at resonance the wave radiated at any intermediate time arrives at the detector with a total additional phase 2Φ. The incoming pair each contributes one phase up to emission and the outgoing harmonic contributes a double phase afterward.

Multiplying the original second-order prediction by exp(2iΦ) reduced the largest discrepancy on the six original positive-coupling measurements from .030064 to .000984. This is a retrospective correction. The prediction for the new experiment was frozen before nonlinear evolution and used the analytical mean integral, with no trajectory-based phase estimate.

On 64 new finest-grid readings, the RMS complex discrepancy was .03303 without a correction, .01656 for one phase, .06597 for the reverse double phase and .001747 for the predicted double phase. The worst two-phase discrepancy was .00641 on the harmonic scale, below the .01 cutoff. These readings include two input signs, two coupling signs and two times on the same trajectory. They are deterministic comparisons with shared inputs.

An independent expansion through fourth order also passed, with RMS .001817 and maximum .00703. The mean-mediated fourth-order term differed from 2iΦ times the original forecast by at most .00147. Its own maximum magnitude was .10845, against .00221 for the return through the second harmonic, .00401 through the third harmonic and .000559 from saturation. The field remained below .103 in magnitude. The comparison supports a finite-time phase shift caused by the generated mean on periodic rings. It does not establish stability as time or volume grows.

Run `sh replay.sh` to regenerate the fourth-order and phase estimates and `sh direct_replay.sh` to repeat all 96 nonlinear C++17 trajectories. R276 provides the independent replay for the archived original cases.
