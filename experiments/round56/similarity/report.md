# Why changing only the response function cannot repair two exponents

Assume the far field has amplitude A=√E/r. Here E is a source parameter proportional to radiated power. Calling it source energy requires a further fixed conversion factor. Assume the probe feels a radial gradient of a cycle-averaged scalar potential V(A), with no other input and one calibration for all sources. Its signed radial acceleration has the form

$$g(E,r)=A V'(A)/r.$$

At fixed amplitude, increasing radius by a factor λ and E by λ² reduces g by λ. The target acceleration proportional to E/r² stays fixed. This conflicts with the target independently of the choice of differentiable V. Locally, if g is nonzero, its logarithmic slope in radius plus twice its logarithmic slope in E equals −1. The target slopes give zero.

For (E,r)=(1,8) and (64,64) both amplitudes are 1/8. Even allowing arbitrary magnitude and sign, the two predicted forces must have ratio eight if nonzero. The optimal relative minimax error against a common target is therefore at least (8−1)/(8+1)=7/9. On the 16-point grid, exact rational arithmetic finds that a rescaled linear response attains this lower bound. We also optimized a freely chosen derivative at every distinct amplitude and obtained the same bound. The value 7/9 depends on this chosen range.

A separate static potential with amplitude E/r would give the target. For the ideal radiating envelope one can also form A³/|∂r A|=E/r. That second construction supplies information about length, requires a separated envelope for a single source and becomes singular at zero gradient. It is a counterexample to extending the exclusion to gradient-dependent laws. Neither control derives a dynamical field equation, and the actual nonlinear source experiments need not have the assumed separable profile.

Run python3 run.py. The experiment is an exact check on a model class. It is separate from the finite probe simulations and their data.
