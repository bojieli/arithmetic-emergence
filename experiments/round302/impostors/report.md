# Can one detector identify a constant, nonzero commutator?

The earlier return test accepts 960 of 3,105 alternatives once the model family expands. A detector at the same location can reject them all by changing the observation time. This is identification within a specified family of dynamics with a calibrated preparation and readout.

## What the detector sees

The five-state label z changes by f(x) mod 5 on each positive y step and stays fixed on an x step. The two paths around a square differ by f(x+1)−f(x). Exactly 20 of the 3,125 functions have a constant nonzero difference. These yield f(x)=ax+b with a nonzero, so n by m loops shift z by ±anm mod 5. A return cannot fix a or b because changing z to az+by preserves the launch and detector and relabels the paths. Including x reflection reduces the list to 85 rooted representatives. We enumerate all functions, including choices of origin.

The preparation repeats every five sites in x,y and stays uniform on the third axis. Both initial slices have value A on the origin of that cell in label zero and vanish elsewhere. Measure the value at one such origin divided by A. The free smooth forecast is

    R(t) = [cos(t √(C L))]₀₀,   L = 4I − adjacency,   C ≈ .208911.

On that grating, fifth steps act trivially. L has order 125 and spectrum in [0,8]. The first unequal integer moments [Lʲ]₀₀ occur at j=4 for 30 representatives, j=6 for 40, j=7 for 11 and j=8 for three. Thus the response distinguishes the target class in principle. We computed moments 0 through 249, sufficient by Cayley–Hamilton on the pair of matrices. The Taylor truncation error for the decimal C in core.py is below 10⁻⁶⁰ by the cosine remainder bound. This precision applies to evaluation of that expression only.

## Predictions and measurements

At time 56 the earlier forecast .29236033 with acceptance radius .10493775 admits f=00010 along with many others. The observed signed-pair false positive count is 960 at d=16,32,64 with exact timing. Shrinking the radius to .00368318 works on those exact pairs. It loses the target on a single negative launch at d=16 with allowed timing error and temporal correction.

Before running the finite-step simulations, we selected observation times from 4,8,…,64 to maximize the minimum absolute separation, using the largest coordinate deviation for multiple times. The new single time is 28 with target .09890170 and radius .02506242. Supplementing time 56 with time 32 gives targets .29236033 and −.14005046 with a common radius .07919402. Using times 56,20,36 gives radius .08778975. Each detector accepts when every coordinate is within its radius.

We tested linear responses, individual signed launches at |A|=.01 and their average after normalization, with exact timing and independent ±2 tick deviations both raw and corrected. At d=16,32,64 every revised detector passed. The smallest margins to the decision boundary were .020779, .075136 and .078567 respectively. Additive perturbations smaller than these bounds in every normalized coordinate preserve the recorded decisions, with timing shifts applied as specified. All three also passed at d=4. At d=1 exact signed pairs passed but all three designs had failures under timing or launch variation. See summary.json for all counts and margins.

The selector optimized over every alternative. The test concerns transfer from free smooth predictions to finite nonlinear trajectories. It does not cover unseen families, unknown clocks or gains, a single isolated launch, or nonperiodic rules. The grating already supplies a period-five reference. The detector does not reconstruct integer multiplication on an unbounded domain.

Run sh replay.sh to regenerate the selection and scores. Set FULL=1 to rebuild and rerun the C++ simulator on the original platform.
