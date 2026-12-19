# State and measurement conventions

The launch repeats the lower magnetic cell of R107/source. The field variable in model.cu is the residual after subtracting the eight-tick checkerboard. With checker value u and residual a, the nonlinear acceleration at a site is

F′(u) a + .2 [(u+a) log(1+a/u) − a].

All modes use K = .20890894205034952 and one-step and five-step neighbors. For positive spatial operator L, write w = q − Pq, S = (1−L/C)Pq, C=12(1+K). The two nonlinear trajectories differ by the acceleration

.001 [(1−L/C)P(w Lw) + (1−P){S Lw + L(Sw)}].

The code uses S Lq inside the last projection. This is equivalent because S is counter-neutral and P commutes with L. A third trajectory evolves the tangent wave a plus the predicted scalar response specified in protocol.md. The signal in that run is the prediction, with no separate uniform offset, external acceleration or fitted spatial normalization.

Each raw file has three consecutive trajectories in order, tangent plus predicted scalar, full log law at zero coupling, and full log law with the additional interaction. Each trajectory contains T rows of 1,247 little-endian doubles. For row k starting from zero, charged diagnostics are at time k while profile samples are at k+1. The first eleven columns are sums over all sites, including counter multiplicity.

1. Squared charged displacement.
2. Charged displacement times L of charged displacement.
3. Squared central-time-difference charged velocity.
4. Physical radius squared times squared charged displacement.
5. Squared charged displacement inside physical radius 4 in narrow launches or 24 in wide launches.
6. Residual field before updating, or five times the scalar prediction on the tangent trajectory.
7. Residual field times L of residual field.
8. Log nonlinear remainder.
9. Squared residual field.
10. Same field as column 6, after updating.
11. Added neutral force including .001, zero on the uncoupled run.

The remaining 1,236 values are six radius sequences in +x, −x, +y, −y, +W, −W order. Each contains 206 samples from zero in increments of .2. Each sample is the counter mean for a nonlinear run or the predicted scalar on the tangent run, with the same spatial tensor filter. The 30³ reference and blank are for aggregate validation only. The profiles on those tiny boxes intentionally wrap.
