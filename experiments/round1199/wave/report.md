# A fast wave on a moving background

At Ωh=.5 the packet traveled at 1.00479 versus the ray prediction 1.00463. At Ωh=.8 the same carrier traveled at .88219 versus .88226. The long-wave speed was .97468. The first packet outran the moving neutral wave. We solved a linear equation about a nonstationary exact solution. This calculation does not measure finite-amplitude propagation.

For j=j₁+j₂+j₃ take X=1.5+.5 sin(hj−ωτ), ω=2√(3B)sin(h/2) in lattice time τ=t/h up to an origin shift. The strain per axis is .5 sinc(h/2) cos(hj+h/2−ωτ). The reduction is exact on disturbances uniform within each plane. Energy is per transverse area. Write s for instantaneous strain, μ for the largest internal eigenvalue and y for the normalized sum of edge coordinates. The quadratic potential per plane is

    [3B(Δu)² + (ry+√(3μ)s Δu)² + h²μX²u²]/2.

The [integrator](wave.cpp) uses kick-drift-kick with the actual moving strain on each bond. The Gaussian width is √N planes with physical normal grid spacing h/√3. The [ray calculation](ray.py) uses normal position x and per-axis lattice wave number k. In the upper frequency W take D²=12sin²(k/2) and s=.5cos(√3(x−ct)). Integrate x′=∂ₖW/√3 and k′=−∂ₓW/√3.

| Planes | Speed at .5 | Speed at .8 |
|---|---:|---:|
| 512 | 1.006785 | .880494 |
| 1024 | 1.005707 | .881483 |
| 2048 | 1.005195 | .881911 |
| 4096 | 1.004930 | .882103 |
| 8192 | 1.004793 | .882194 |
| Ray | 1.004629 | .882256 |

The table uses the finest of three steps. At T=1 on 8192 planes the outermost 2.5% on both sides held below 5 × 10⁻¹¹ of the measured energy. The last step halving changed each speed by less than .000075. Energy ratios were 1.00959 and .96902. The background can exchange energy with a perturbation. Both cases met the [forecast](protocol.md). The exterior speed for varying neutral waves requires a separate [argument](../../round1197/variable/report.md).

Run sh run.sh and use the R408 Python environment to run ray.py. See measurements (`measured.log`) and ray output (`ray.log`).
