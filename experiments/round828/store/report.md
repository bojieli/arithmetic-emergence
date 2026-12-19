# R828 · Local storage can finance edits if nearby bonds share energy

**Six-bond sharing supported a median 87.5 switches from an initial uniform strain with no refills.** At 90% capture the local flux rule reduced the median W carrier split from 1.619% under affordable random edits to 1.222%. Both W split and stiffness excess improved on all 16 paired paths. With independent proposal streams both improved on 12/16. Requiring each bond to pay its own cost blocked every switch, as did equilibrated starts with empty stores.

## Accounting

Use [R822](../../round822/local/report.md) diffusion of strain S under the axial stiffness b, with F=bS, α=.22 and update δS=α(F_left+F_right−2F). Preserve each label's mean strain of one. In units of twice the mean elastic energy E=mean bS², credit the following release to a spatial bond, summed across all 125 channels and divided by L×125.

    Dⱼg = α[(F_left−F)²+(F_right−F)²] − b(δS)².

Every term is nonnegative since 2α max b<1. Summing gives exactly the fall in E by discrete summation by parts. This allocation shares each squared flux difference equally between the two sites. It is one possible assignment of the available work. At each site store fraction η before thermalization and put the rest in an inert heat sink. An atomic switch at fixed S costs mean (b_new−b_old)S². In the primary experiment only the six proposed bonds can pay. Reject when their balances are insufficient, otherwise debit in proportion to each balance. There is no borrowing, spatial storage diffusion or external refilling. The code would recover a fraction of any exothermic switch, but none occurred.

With D the cumulative relaxation release, W the cumulative switching expenditure, C the remaining spendable energy and H the heat, the observed ledgers obey

    E = E₀ + W − D,    C = η D − W,    H = (1−η) D,    E+C+H = E₀.

Repeated release permits W>E₀. For η<1, C≥0 and E≥K≥c*² imply **W ≤ η(E₀−c*²)/(1−η)**. This is a throughput bound on the tested constant-efficiency runs. At η=.9 and E₀=.9495 it is about 3.97. Finite throughput alone does not bound the number of arbitrarily cheap moves. With η=1 the mathematical ledger permits indefinite reuse. The model does not convert heat back to work. Recovering energy as usable work before dissipation, holding it losslessly, evaluating proposals for free, pooling internal labels and mechanically switching material without a further barrier are added assumptions. Even the most favorable run starts with an externally specified nonequilibrium field. The original graph supplies no such device.

## Comparison and controls

[Protocol](protocol.md) · [Follow-ups](extension.md) · Summary (`summary.txt`) · Data (`data.txt`) · Audit (`audit.txt`). Use the first 16 [R819](../../round819/relax/report.md) primitive closed 125-step paths and identical uniform six-step redraws conditioned on fixed segment endpoints. The unbiased rule requests every nontrivial redraw. Affordability can itself bias acceptance. The directed rule requests only predicted improvements using R822's local six-bond flux sensor, known length and unit mean strain. No stiffness objective or clock readout directly enters a decision. Use 16 nearest-neighbor ticks per proposal for 1250 attempts. K excess means K/c*²−1. W RMS is the normalized weighted spread of carrier branch speeds around the coherent speed in the final frozen material at h→0. The measurements concern linear transport after freezing, not clock time during switches.

| Uniform start | Accepted, median | Expenditure | Store left | Heat | K excess | W RMS |
|---|---:|---:|---:|---:|---:|---:|
| η=0, either rule | 0 | 0 | 0 | .436 | 1.073% | 1.579% |
| η=.5, unbiased | 29.5 | .212 | .111 | .324 | 1.037% | 1.660% |
| η=.5, directed | 19 | .141 | .149 | .289 | .901% | 1.504% |
| η=.9, unbiased | 150.5 | 1.622 | .230 | .206 | 1.014% | 1.619% |
| η=.9, directed | 87.5 | .988 | .295 | .143 | .678% | 1.222% |
| η=1, unbiased | 289 | 4.386 | .434 | 0 | .984% | 1.638% |
| η=1, directed | 152.5 | 2.313 | .437 | 0 | .595% | 1.226% |

All table entries are medians. For a directly summable check, the primary directed endpoint means are E=.511939630, C=.298148284 and H=.139412086. Their sum is .9495. Independent recomputation gives total residual below 4.5×10⁻¹⁴ and each ledger residual below 8.4×10⁻¹³ including the 100-sweep runs. Stores and heat remained nonnegative. There were 19,322 nontrivial proposals, 10,269 requests and 8,926 denials for insufficient local balances. Of 1,343 accepted switches, 552 raised fully relaxed K. The median paired directed/unbiased W ratio was .832. Three directed endpoints had W RMS below 1% and none brought every mass branch within 1%. The independently seeded proposal streams gave directed 1.317% vs unbiased 1.520% W RMS.

- **No initial release.** At the same mean strain with the equilibrium field F_g=L/Σⱼ(1/bⱼg), empty stores and η=1, neither rule switched. The solver skips the exactly stationary ticks in this control and checks every proposal. The initial energy is lower because the strain has already relaxed.
- **No recycling.** Crediting only the first 16 ticks with η=.9 gave 21 median directed edits, expenditure .204 and W RMS 1.424% vs 1.614% unbiased. Both improved on 12/16 pairs. The initial energy release alone can drive a smaller effect.
- **Debit range.** Own-bond payment at η=.9 yielded zero switches despite .392 median stored. Drawing from 24 bonds gave 150.5 directed edits, 3.460 expenditure and W RMS 1.153%. The larger window helped exhaust a finite budget and still gave 1,115 uphill switches among 2,419. [R833](../../round833/transfer/protocol.md) investigates finite transport.
- **Timing.** At η=.9 and 64 ticks per attempt, directed W RMS was 1.167%. Waiting 1024 ticks after acceptance, one after rejection and spending the same 80,000 ticks gave 1.208%. The large adaptive scheduling advantage with unlimited work in R822 did not repeat in these medians.
- **Longer exposure.** After 100 sweeps on eight seeds at η=.9, the directed path had 183 median accepted moves and W RMS 1.077%, compared with 321 and 1.508% unbiased. Every seed still accepted edits after sweep 50. At η=1 the corresponding splits were 1.146% and 1.171%, with 1751 and 2931 median edits. Large throughput does not reliably improve selection. None of these longer runs achieved all branches within 1%.

Run `sh replay.sh` in this directory with clang++, NumPy and SciPy. [Source](closed.cpp) · Long runs (`longdata.txt`) · Strict debit (`strictdata.txt`) · Independent proposals (`rngdata.txt`). In measurement tables sensor 0 means unbiased, 1 directed. The ticks value −16 flags initial-only capture, 1024 denotes the adaptive schedule. Equal-time controls differ in initial energy and the nonlinear evolution of a clock was not simulated.
