# R336. Full-history separation with an explicit bandwidth bound

Keep the finite linear dynamics, equal initial slices and X,Y grating of R328. At side 120 use a common unknown W profile

    F(W)=Σ_l p_l cos(k_l W),   k_l=2πl/120,   p_l≥0,   Σ_l p_l=1.

Thus the amplitude is bounded by one, F(0)=1, and F can change sign. The same profile is used in the two models being compared. These are neither arbitrary independently fitted profiles nor general signed Fourier coefficients. Limit k_l by a fixed physical cutoff K≤πd to stay on the first lobe of the long-link dispersion. Use the complete normalized histories, every tick through physical time 32, on the two nonzero harmonic pairs. The neutral history is identical across rules. Permit either common assignment of the two nonzero pairs. Compare the target 01234 with all 84 alternatives at d=1,2,4,8 and K=.5,1,2. Explore K=3,5,8,12,20 where allowed and K=πd on at least the R332 close alternative 01034. Distinguish full-panel minima from illustrative upper bounds for particular alternatives.

For each negative and assignment, form A whose columns are both harmonic differences over all times at a single W frequency. Solve

    min ||A p||∞,   p≥0, 1·p=1.

Report a feasible upper bound from the observed p and a dual lower bound min_l(wᵀ A)_l for any w with ||w||₁≤1. Recheck signs and scale explicitly after optimization. Report numerical gaps and independently validate the closest profiles by direct cell recurrence, avoiding eigenspectral interpolation. A distance ≤2η implies that an adversary can make all measured samples agree within post-normalization error η by moving each history to their midpoint. A distance >2η rules out that ambiguity in this restricted comparison. Use η=10⁻⁶. Predict the fixed low-frequency panel stays distinguishable and any near-collision occurs primarily when the admitted physical wavenumbers increase.

Report maximum support frequency, −F″(0)=Σ p_l k_l², and the spatial mean squared gradient relative to field norm, Σ_{l>0} p_l² k_l² /(2p₀²+Σ_{l>0}p_l²). The last quantity is a continuum interpolation cost, independent of the lattice kinetic convention. Report discrete W Dirichlet cost as a separate quotient. Scaling the bandwidth with resolution changes the permitted launch class. Do not infer a continuum limit from those scaled trials.
