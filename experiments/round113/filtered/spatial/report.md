# A low-pass alternative protects the launch by suppressing the upper carrier

With T=I−L/C and S=TPu, replace the charged field in the interaction by v=Tw. The extra potential −γ⟨Sv,Lv⟩ leads to the full reciprocal force γT[P(v Lv)+Q(S Lv+L(Sv))]. There is no saturation here. This is a short 400-update, 320²×640 trial with width 9.5 and the same launch and mesh conventions as the [site law](../report.md). The lower mode uses R96's design(1,.16). All forecasts in [protocol.md](protocol.md) held.

At amplitude 70, the peak magnitude remained below 156 for either sign through tick 400. The core action ratio was .967865 for either sign and .967850 at zero. Last-quarter velocity was −.208618 versus −.208586 and the transverse and axial widths for positive γ were 1.00393 and 1.00570 times launch. The mean displacement reached ±.5394 at the endpoint. The unfiltered strong packet had already reached the guard at tick 53.

The cost depends strongly on the carrier. The initial source ratio is ⟨Tw,LTw⟩/⟨w,Lw⟩. The following ratios use matching initial data, and the final column compares the actual two weak γ=.001 trajectories with and without the filter.

| Weak carrier | Plane-wave estimate | Finite packet, CPU | GPU initial | Projected mean response ratio at tick 128 |
|---|---:|---:|---:|---:|
| Upper | .0032565 | .00342456 | .00342456 | .0034245 |
| Lower | .889126 | .885423 | .885423 | .885423 |

The weak packet amplitude was .2. At tick 400 the filtered upper and lower means were 8.607×10⁻⁶ and .00013046 versus unfiltered .0025134 and .00014734. The lower-band velocity was .79133 against the same velocity to five decimal places at zero coupling. Its transverse width grew to 1.396 times launch and its core ratio was .86939. This does not establish long-term confinement.

## Independent source check

For a monochromatic eigenmode λ the ratio is (1−λ/C)². For finite packets define Dⱼ=⟨w,Lʲw⟩. Then the exact ratio is 1−2D₂/(CD₁)+D₃/(C²D₁). In a single counter character the launch separates as a product of the transverse complex cell and axial profile. The operator splits into commuting transverse and axial pieces. [moments.py](moments.py) independently computes the moments by binomial convolution using the twisted two-dimensional operator and the one-dimensional periodic operator, with no three-dimensional evolutions. Taking the real field gives a factor ½ in a counter average. All three nontrivial launch types match the GPU ratios within 3.0×10⁻¹⁴ relative error. The finite bandwidth explains the 5% correction to the small upper-mode estimate.

Run `python3 run.py` then `python3 moments.py`. The separate scalar potential tests in R110 (`../../../round110/clockmatter/audit.json`) check the variation without using CUDA. The source suppression is a consequence of the additional filter. It is not a prediction from the counter multiplication law.
