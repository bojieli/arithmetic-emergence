# Can a single launch recover a product without separate start times?

Both sources can start together. In a dense simulation, one detector using one fixed set of thresholds decoded all 25 products modulo five. The construction requires spatial offsets, calibrated initial memory and a detector at the operand-dependent meeting point. A fixed clock offset was correctable. Timing errors that varied independently between samples mostly destroyed the readout.

## Independent update and original test

Use a periodic grid with coordinates $(x,y,w,r)$ of periods $(10,10,9,5)$. Each site has two neighbors along each of x, y and w. A y step of sign s also increments r by sx modulo five. At each tick compute every one of the 4,500 new values from six incoming neighbors,

$$
u_{t+1}=1.72u_t-u_{t-1}+0.04\sum_{j\sim i}u_t(j)+0.008u_t\log|u_t|,
$$

with the nonlinear term zero at zero. The solver uses dense C++ arrays and reads incoming values independently of the sparse outgoing update in round 39. Fold the output by summing all five r values at $(a,b,0)$.

First repeat the original protocol. Launch a unit pulse at $(a,0,0,0)$ at tick T−b and a coded vector at $(0,b,0,r)$ at T−a, where $T=\max(a,b)$. Its five levels are 0.1, 0.3, 0.5, 0.7 and 0.9 in that order. The two shortest paths meet at tick T. A straight traversal of d steps with input z contributes an isolated folded background at T+1 of

$$
z(0.04)^d\left[(d+1)(1.72+0.008\log z)+0.004d(d+1)\log(0.04)\right].
$$

Sum the six isolated backgrounds and add the nonlinear excess from the colliding pair of amplitudes x and y,

$$
S(x,y)=0.008[x\log(1+y/x)+y\log(1+x/y)] .
$$

All 25 scalar observations matched this prediction within $1.8\times10^{-15}$ and decoded correctly using operand-specific thresholds.

## One common launch and one fixed codebook

Make both shortest distances four steps using the w coordinate. At tick zero place the first pulse at $(a,0,4-b,0)$ and the coded vector at $(0,b,a-4,r)$. Divide each source by the number of shortest paths $C_d=\binom4d$, with d equal to b for the first and a for the second. The ordinary displacement and w steps can occur in any order. The w offsets have opposite signs, so the shortest paths share no site before arrival. At the folded detector the first front has amplitude $c=0.04^4$ at residue ab modulo five. Each coded component arrives at the same tick with amplitude c times its original level.

The next sample also contains backgrounds from each separate source. They depend on d, and one extra step can wrap around the nine-site w cycle. Measure five isolated backgrounds per source. Let $B_d$ denote that source's folded value at tick five. At its starting site set its initial memory $u_{-1}$ to $(B_d-B_2)/(cC_d)$, shared equally over the five components for the coded source. This second initial datum is prepared alongside $u_0$. The memory term enters with a minus sign at tick one and can reach the detector at tick five only via shortest paths. It subtracts exactly $B_d-B_2$ without changing the first front. Neither source calibration uses the other operand.

The decoder receives the folded value alone with synchronized sampling. It chooses the nearest of five numbers obtained by adding $S(c,c z)$ to the sum of the two calibrated backgrounds for each code level z. The minimum separation was $3.33\times10^{-9}$ around a background of $7.42\times10^{-5}$. The largest prediction error was $1.36\times10^{-20}$. Omitting memory correction while keeping these thresholds yielded only 4 of 25 correct.

Reversing the y shift returned −ab, removing it returned zero, and replacing x by its parity returned $(a\bmod 2)b$, all modulo five. Each alternative matched its own rule for every pair. Removing the nonlinear term or making every coding amplitude 0.5 left less than $10^{-16}$ variation across pairs after separate calibration. A forced nearest-label decision is meaningless for these constant controls.

## Clock and alignment test

For each pair generate 200 independent observations and shuffle all 5,000 records. The decoder gets only the folded trace. Add zero through four unknown leading ticks. For fractional early sampling by δ replace each sample by $(1-δ)Y_t+δY_{t-1}$, then add Gaussian measurement noise. This is an assumed linear readout filter on discrete data.

The first nonzero sample ideally equals $M=3.5c$ regardless of the operands. Detect the first reading above $0.5c$. Reject it outside $[2.65c,3.6c]$. For first and second readings P and Q, estimate $δ=1-P/M$ and decode $(Q-δM)/(1-δ)$. With integer offset alone the onset detector recovered every product. With a common offset uniform from zero through 0.2 ticks, onset detection alone got 1,800 correct in the noiseless setting. That is the number of zero products.

| Noise standard deviation | Correct after offset correction, out of 5,000 |
|---|---:|
| 0 | 5,000 |
| 0.0000000001 | 4,951 |
| 0.0000000005 | 3,086 |
| 0.000000001 | 2,237 |
| 0.00000001 | 1,377 |

Redrawing the fractional offset independently for every sample reduced performance to 1,270 of 5,000 at noise $10^{-10}$. Delaying one source by one tick violates the common-front assumption. At noise $10^{-9}$ the gate rejected all 5,000 trials for each delayed source. The procedure detects these failures without reconstructing their missing products.

The protocol trades separate launch times for spatial preparation and calibration. The test uses one joint launch per product after ten isolated calibration runs. It assumes a known gain, known code levels and exact source placement. It measures residue-dependent nonlinear mixing in a deliberately specified graph.

Run python3 run.py with a C++17 compiler. A clean repeat produced identical results.json.
