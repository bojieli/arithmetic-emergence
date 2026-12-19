# R1240 | Two frequencies bound by a common mean depression

The leading weak-field equations admit a nodeless radial pair. At the requested scale the launch puts **84.40% of nonneutral energy and 81.73% of total energy** inside radius 24. The profile solves an averaged model. Its actual field equation residual is appreciable at this scale. See [R1242](../../round1242/binding) for direct nonlinear tests.

## Launch

profile.txt (`profile.txt`) has numeric columns r, U, A₀, A₁ on 0…1024 with step .125. params.txt (`params.txt`) has one line giving ω₀, ω₁, C, L, ε. Beyond the grid set U=C/r, A₀=A₁=0. The R1218 eigenvectors are φ=exp(2πix/5), ψ=v(x)exp(2πiz/5), with v the positive lowest q=1 Harper vector of unit mean square. Label order is 5x+z. Launch the actual field and velocity as

    q = 1 − U + A₀ Re φ + A₁ Re ψ
    q_t = ω₀ A₀ Im φ + ω₁ A₁ Im ψ.

The frequencies are .384901131285 and .335434093048, with free masses .415626937777 and .359435670680. At the center U=.13283238, A₀=.10677713, A₁=.09030017. Both ∫Aⱼ²r²dr equal 10.18370163. The 1/r tail coefficient is 1.61834966. These data prescribe a common vacuum one and zero incoming oscillatory tail. The Coulomb tail is static only within the envelope description.

## Equations and scaling

Write q=1+w, and let M be [R1218](../../round1218/central/graph.py)'s nonnegative graph Laplacian. Expanding q M(q²)/2 gives Mw + w Mw + M(w²)/2 + w M(w²)/2. For the leading state w=−U+Σ Aⱼ Re[φⱼ exp(−iωⱼt)], the label mean of the quadratic force is Σmⱼ²Aⱼ²/2 by orthogonality. Its fundamental part is −2U Mw. The remaining quadratic terms drive off-carrier harmonics. Projecting onto the mean and the two carriers gives

    −B ΔU = Σ mⱼ² Aⱼ² / 2
    −B ΔAⱼ − 2mⱼ² U Aⱼ = −(mⱼ²−ωⱼ²) Aⱼ.

Here B=.95. For weak binding let amplitudes and squared-frequency detunings have order ε and gradients scale as √ε. Eliminated harmonics can feed back on these equations at higher order. The reduction assumes this feedback is small and no exact secondary resonance intervenes. It does not imply that all nonlinear terms are phase matched.

Define x=r/L, ε=B/(m₀²L²), μ=m₁²/m₀², and u=x A₀/ε, w=x A₁/ε, g=2x U/ε. Fix the first scaled detuning to one. Then

    u″=(1−g/x)u,  w″=(λ−μg/x)w,  g″=−(u²+μw²)/x.

[solve.py](solve.py) imposes all three functions zero at x=0, u=w=g′=0 at x=36, and ∫(u²−w²)dx=0. The computed λ=.678052541267, g(36)=3.65769931524. Select L so 85% of the leading charged energy ∫(u²+μw²)dx is inside r=24. This gives L=6.21472441304, ε=.142387701819. Increasing the outer coordinate to 48 and tightening the collocation tolerance changes sampled profiles by less than 2×10⁻¹². Refinement (`mesh.csv`)

The [energy check](check.py) uses the exact potential 〈q²M(q²)〉/8. Energy units throughout exclude the common 4π and average labels. At launch total E=1.44051074, mean gradient .07005511, charged gradient .03502756. The mean gradient includes the analytic exterior integral BC²/(2R). The mean gradient equals twice the charged gradient to 10⁻¹². This virial relation follows by varying the norm-preserving dilatation in the reduced gradient minus mean-binding energy, whose two terms scale quadratically and linearly.

A branch of the reduced equations follows by multiplying both A and U by s² while evaluating at sr. Squared detunings multiply by s², the Coulomb coefficient and each integrated quadrature norm by s, both gradient energies by s³. At s=.75 the nonneutral fraction inside 24 falls to .63920. At s=.625 it falls below half. Launch table (`launch.csv`)

## Omitted harmonics

[born.py](born.py) expands the full residual as a polynomial in both carrier phases. Relative root mean square is measured over both independent phases, labels and radial volume, normalized to Mw on the carriers. At s=1 it is .1200. Largest isolated terms are the sum and difference frequencies, each .06471. At s=.5 it is .03241. The residual includes closed harmonics. Decomposition (`residual.csv`)

For an open frequency Ω=jω₀+lω₁ and graph mass m, p²=(Ω²−m²)/B. With projected positive harmonic coefficient R in the residual, the free outgoing estimate of energy flux divided by 4π is

    2Ω p/B · 〈|∫r² sinc(pr) R(r)dr|²〉.

At s=1 the sum frequency .720335 into mass .672499 contributes .00039547 of .00042070, or 94%. The full source contains cubic corrections. The same channel computed with only the quadratic forcing gives .00056402. At s=.875 and .75 the summed estimates drop to 1.59×10⁻⁵ and 2.25×10⁻⁷. This is a free propagation diagnostic on frozen profiles. The long-range mean, near-threshold distortion, core adjustment and secondary harmonic sources may change it substantially. No lifetime follows. Entries below 10⁻²⁷ are omitted, so the zero at s=.25 is a reporting floor. The tiny nominal mass 5.4×10⁻⁹ is the numerical null eigenvalue. Open channels (`born.csv`) · Refinement (`scales.csv`)

[Launch protocol](protocol.md) · [Radiation protocol](born.md) · [Replay](replay.sh) · Verification (`replay.log`)
