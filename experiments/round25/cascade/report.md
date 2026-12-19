# Can one generated sum drive another?

**Yes, with external phase control and relaunch.** In a simulated logarithmic field, modes 1 and 4 generated mode 5. Feeding the processed field into a second stage with mode 2 produced a dominant mode 7. Deleting mode 5 before the second stage suppressed the final signal by a factor above ten billion. The signal weakened so sharply that additional stages would face a severe precision problem.

## What the field does and what the controller does

Use the Gaussian subsystem from round 21. In continuous external space the envelope $e^{-0.1|x|^2/2}$ cancels the spatial variation of the logarithmic force against the external Laplacian. The remaining complex displacement on a periodic internal ring of p sites obeys

$$\ddot u_j=(p/12)^2(u_{j+1}+u_{j-1}-2u_j)-(1.3-0.1\log|u_j|^2)u_j.$$

Each launch starts with $\dot u=i\sqrt{1.3}u$. Write E for the displacement after one time unit. Define $e_r(j)=\exp(2πirj/p)$. Each input is $A e_r$, initially $A=0.15$. For two arbitrary input arrays X and Y, compute

$$P_K(X,Y)=K^{-2}\sum_{a^K=b^K=1}\overline{ab}\ E(1+aX+bY).$$

The constant 1 is a fresh neutral reference field. The controller independently cycles both phases, measures complex displacements at every site, combines them coherently and resets velocities on relaunch. The cascade computes $P_K(P_K(X,Y),Z)$. It forwards the whole first array. The algorithm uses no expected output index to route this array. Only diagnostic Fourier measurements and deletion controls use that index. Storing and replaying the array requires $2K^2$ simulations in total. A physical implementation would need independent preparations or copies and phase stability. The finite basis and exact complex measurements are assumptions.

Why should it work? Around a unit reference write $u=1+w$. The nonlinear term $u\log|u|^2$ contains $w^2/2$, giving an initial acceleration contribution $0.1abXY$ for $w=aX+bY$. Pointwise multiplication gives $e_i e_j=e_{i+j}$ modulo p. More generally translation symmetry implies that projection onto phase orders $(1,1)$ with continuous phase averaging transforms as harmonic $i+j$ for pure inputs. Translating the inputs simply shifts the two phase integration variables. Finite K also accepts orders congruent to 1 modulo K in each variable. The controller supplies the choice of phase orders. Symmetry predicts the label but cannot guarantee useful amplitude at the selected time.

## Signal and false positives

Use $p=48$, $K=4$, 32 centered time steps with a second-order launch. Take absolute Fourier coefficients normalized by p. Over all 64 ordered triples with indices from 1 through 4 the final largest coefficient always gave the sum. Its amplitude ranged from $6.41×10^{-8}$ to $4.13×10^{-6}$. The strongest competing line reached at most 14.4% of the target. This is an exhaustive test over a small prescribed set with substantial symmetry, without measurement noise.

For $(1+4)+2$, amplitudes fell from 0.15 to 0.000307 to $1.99×10^{-7}$. The root sum of squared amplitudes in all other modes was $2.40×10^{-8}$ after stage two. Halving all input amplitudes reduced the intermediate by about four and the final by about eight, as expected for successive quadratic mixing with a fresh operand. Rescaling the entire intermediate to RMS 0.15 required 489-fold amplitude gain. This raised the final target to $9.73×10^{-5}$ and also amplified contamination. Such gain is external. The amplitudes are field coefficients, not energy efficiencies.

* Removing harmonic 5 from the processed intermediate left $1.50×10^{-17}$ in mode 7. Across six cases including repeated and signed inputs and a wrap past the signed frequency boundary, the surviving fraction was below $1.7×10^{-8}$. Removing the neutral reference or disabling the logarithm in stage one, or omitting the intermediate in stage two, gave projected target magnitudes below $10^{-13}$ in the respective stage.
* As a separate control, forward the full displacement $E(1+X+Y)$ directly, adding Z and resetting velocity. This retains the old reference and skips phase cycling at both stages. Mode 7 reached $1.27×10^{-5}$ but remained at $1.28×10^{-5}$ after deleting mode 5. The largest mode was zero. Other pathways can produce the desired label. This control changes several operations and does not isolate the effect of any one of them.
* At K of 2 the strongest final mode was −1. At K of 3, 4 and 8 the strongest was 7, with total competing RMS respectively 91%, 12% and 0.0019% of its amplitude. At K of 8 the controller required 128 launches.
* At fixed p of 48, increasing steps from 32 to 128 shifted the final target from $1.991×10^{-7}$ to $1.982×10^{-7}$. At p of 192 the result was $1.943×10^{-7}$ with 128 steps and $1.942×10^{-7}$ with 256. The qualitative result survives these changes. High harmonics near the lattice boundary need separate checks.

The result establishes externally assisted composition of two sums within a constrained field subsystem. Autonomous regeneration, arbitrary depth, tolerance to hardware errors, and integer multiplication remain untested here. Run `python3 run.py` to regenerate `results.json`. Two runs reproduced identical output.
