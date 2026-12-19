# The global product readout has an exact bandwidth restriction

R285 used inputs with a fixed period in sites. R293 reduced their amplitudes with spacing. Here the physical wavelength itself stays fixed. Use a periodic unit square of N = 5n sites on each side and a five-valued counter z, with two identical starting slices

    u = .06 cos(2π(x−j)/N) + .2 cos(2π(z/5 + by/N)).

A unit step along y shifts z by qx. Long steps traverse five links. These inputs are smooth in the stated coordinates. The nontrivial counter pattern is resolved and can vary rapidly under transport along an edge. Simultaneously changing the choice of local counter basis can change the meaning of coordinate smoothness.

**Exact selection rule.** Translating x by five preserves all links and leaves the second wave unchanged. The uniform mean M(j) therefore has M(j+5)=M(j) at every tick. On the N launches only Fourier indices divisible by n survive. For n>1 the original first coefficient is identically zero even with interactions. More generally a neutral wave with integer frequency a imposes the condition n divides a times the phase index. This test changes the y winding too, so the original modular identity cannot simply be assumed at the new scaling.

**Direct calculation.** At time .8, for q=1 and b=0, the magnitude of the first permitted coefficient (index n) went from 1.47 × 10⁻⁸ at n=2 to 1.25 × 10⁻¹¹ at n=4 and 1.23 × 10⁻¹⁷ at n=8. It stayed below 10⁻¹² through n=128 for both windings and all tested twists. This is a numerical statement for this family at the sampled times. Nonlinear generation of the allowed high harmonic is possible.

**What remains measurable?** At n=128, switching q from one to two changed the phase average by 6.75 × 10⁻⁸ at b=0 and 7.70 × 10⁻¹⁰ at b=1. The b=0 difference increased to 2.91 × 10⁻⁶ at time 1.6. Turning off the coupling erased dependence on q. Sign reversal of q reflects the phase scan. The uniform-source study isolates the cause.

**Validation.** The nonlinear rule preserves the form A(x) + d(x) cos(2π(z/5+by/N)). Opposite y edges cancel the sine term. The counter average of the squared cosine is one half. smooth.cpp evolves both real profiles with the tuned four-step background, reporting every launch independently. The physical y potential is

    D(x) = 2K[1−cos(2π(qx/5 + b/N))] + 2J[1−cos(2πb/n)]
    J = (1+K)n²−K.

full.cpp directly evolves every real site with the printed background for 32 ticks. At n=1,2,4 all 180 selected means agreed within 1.79 × 10⁻¹⁶. The envelope peak bound stayed below .267. The 30,600 reduced records include repeats related by translation and measurements at different times. They do not count independent trials.

Run sh replay.sh. Each scores.txt data row after the first two lines gives b, time in units of .2, n, absolute first and nth coefficients at q=1, phase mean at q=1, difference for q=2 versus 1 and reflection error.
