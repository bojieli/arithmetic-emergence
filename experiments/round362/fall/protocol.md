# R362. Does interpolation restore common free fall?

All numerical work on cloudml CPU. Keep the continuous Hamiltonian with a=1, b=0 from R361 and replace the quadratic graph stiffness by

    L = Σ [ (2−V−V*)/25 + (2−U f(V)*−f(V)U*) ].

Here U is each primitive unitary step, V=U⁵, and f(v)=Σ wⱼvʲ is Lagrange interpolation on j=−3,…,3 evaluated at 1/5. Use the same five-label area graph. For an exact static background Q=gX or gW release a real standing perturbation of zero displacement and Gaussian velocity in the flat-inertia coordinate as in R361. Test all five bands at zero transverse Bloch momentum for counter characters r=1,2 in both directions. No Lorentz preparation or imposed trajectory.

Predict the acceleration divided by −g tends to one for every band along X and W with a broad packet, weak gradient, long time before significant momentum change. Test t=80,160,320 and widths 40,80,160 with g=5×10⁻⁶. Include gradient reversal and doubling, a zero-gradient check, increasing Chebyshev order and spatial padding. Check also narrower packets to expose finite bandwidth. Check energy, boundary influence, and an alternate local assignment for signed bond energies.

Controls at the same graph spacing are the original unit-edge stiffness, fifth plus unit edge with f=1, linear interpolation on {0,1} and quadratic interpolation on {−1,0,1}. Predict the first two controls fail across charged bands. Linear interpolation matches the phase slope but leaves a second-moment defect. Quadratic interpolation should already recover the same limiting curvatures. Test dispersion derivatives and the independent spatial field evolution against these predictions. Distinguish an exact curvature statement from a universal law at finite momentum or in nonlinear gravity.
