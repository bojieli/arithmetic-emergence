# R353. Does a dense region keep the field that formed it?

**All four tagged regions lost over half of their initial tagged power within 17 steps, even allowing arbitrary translations of the region.** With quarter steps the corresponding bound was 19. The interaction still enhanced local retention over free propagation. One region averaged more total power than it started with while retaining only 12.1% of the original tag there. An intensity peak alone is insufficient evidence for a material object.

## Preparation and unaltered field histories

Use R352's filtered random fields at L=30, magnetic charge r=1, n=1 and seeds 11–14. Evolve with the focusing map through time 160. Its free part is the unitary positive-frequency branch of the R344 quartic graph. Each half kick is multiplication by exp[i d g ρ/(2(1+ρ/4))] at density ρ, g=.5, step d. Time is in four-tick strobe units. At that instant select the hottest site and let S be the 27 sites at offsets {−5,0,5}³. This mask follows a single fifth-step residue class. It is a sparse sample of an eleven-site-wide neighborhood. All amplitudes remain in the dynamics.

Define t=0 at selection. Let U_t be the product of all linear propagators and phase multipliers actually applied to the evolving total field ψ during the next t units. Once evaluated on this trajectory the product is unitary. Transport

    a_t = U_t 1_S ψ₀,    b_t = U_t (1−1_S)ψ₀.

Then ψ_t=a_t+b_t and the two components remain orthogonal globally. For any mask D, using Q=‖a₀‖²,

    ‖1_D ψ_t‖²/Q = ‖1_D a_t‖²/Q + ‖1_D b_t‖²/Q + 2 Re⟨1_D a_t,1_D b_t⟩/Q.

The three terms are tagged power, power contributed by the surroundings and interference. The tag follows the original phase history. It is neither the equation linearized with respect to initial data nor a separately measured species. Its definition depends on the split into site phases and free propagation. In particular the isolated evolution of the same initial a₀ in R352 has a different phase history.

The protocol requires at least half the tag in S at every observation for fixed retention. For a mobile candidate use max over every translated copy of S at each step. This is generous to possible movement because the center can jump arbitrarily. Failure excludes this specific size and shape criterion. It does not rule out broadening, splitting or different supports.

## Intact results

For full steps the first times below half in the best translated mask were 3, 17, 9 and 6. For quarter steps after the same preparation they were 3, 19, 8 and 11, sampled at integer times. Over t=80…160 inclusive the fixed tagged fraction averaged 5.23–8.01% with full steps and 4.84–12.08% with quarter steps. The best translated means were 10.79–13.31% and 8.78–20.05%. Fixed means for the linear continuation of the same prepared fields were 1.02–1.15%. A comparison tag at a center displaced by (+11,+11,+11) on the identical nonlinear history gave .61–.86% fixed retention. Its initial charge differs because that location was not selected for its intensity.

For seed 12 with quarter steps the fixed mask averaged 1.07834 times its initial total power. The original tag contributed .12084, the surroundings .63003 and interference .32748. A local additive interpretation would miss about a third of the initial power in this example. At the original center alone the corresponding terms were .00830, .04096 and .02401 in units of the initial 27-site power. The example also shows why the conditional non-dispersion proof for an isolated compact patch cannot be applied to the intact field.

Each unaltered unit-step continuation reproduced the R352 selected location, initial tag norm and average total density at the center. The worst relative norm or normalized orthogonality error in the tag tests was below 2.70×10⁻¹³.

## Distant changes that leave every initial density fixed

Using the same mask and fields, rotate phases only on sites at periodic Chebyshev distance at least 11 from the original center. Use independent uniform angles in [−π,π] and a second version multiplying the same angles by 10⁻⁴. These are distant in short-hop coordinates. The projected free propagator has unbounded spatial support. This is a sensitivity test and gives no causal-front estimate.

The weak perturbations had initial global relative amplitude distance .000143–.000148 and zero distance in the mask. At time 80 the global distances were 1.12–1.19 and fixed-region distances .397–.525 in units of √Q. Differences here use the actual complex fields without global phase alignment. The weak perturbations preserved the first mobile half-loss times in these samples. Full randomization changed them to 4, 13, 8 and 6. For seed 12 the full change reduced mean late best-mask tagged retention from 13.3% to 2.39%. A persistent peak cannot be inferred from insensitivity to the first few steps alone.

## What if the label is a measurable second species?

In a separate control add a second field with the identical free propagator and a common phase determined by the sum of the two powers. Inside S replace (ψ,0) by (√(1−ε)ψ,√ε ψ). The initial local power is unchanged. This time powers add without interference and the two norms are separately conserved. To avoid tiny normalizations the code evolves the second amplitude divided by √ε. For ε=0 this scaled field is exactly the passive tag. At finite time convergence to it follows by continuity of the finite sequence of smooth maps.

For ε=.01 the relative amplitude difference of the scaled second field from the passive tag at time one was .00031–.00049. Reducing ε to 10⁻⁵ reduced it to 3.11–4.89×10⁻⁷. The first times above relative error .1 ranged from 24 to 40, then 69 to 90, then 125 to 146 at ε=10⁻⁹. The smallest tested marker ε=10⁻¹³ stayed below .004 through time 160. Roundoff matters for such a small intervention. The finite-time trends do not establish any asymptotic instability exponent.

At ε=1 the marker contains the entire initial region. Mean late best-mask retention was 25.9–41.2% with unit steps and 32.6–49.7% with quarter steps. In every case the minimum over time was below .33. A fully observable second species changed the subsequent dynamics substantially and still failed the half-retention criterion. These results concern four previously selected random preparations in one volume, with no independent population estimate.

## Replay and columns

Run ./replay.sh with clang++, Python and the R352 and R344 dependencies present. protocol.md and mark.md record the successive designs. The summary and sample filenames end in the number of substeps per unit after selection.

* summary files have a header. Mode 0 is unaltered, 1 randomizes distant phases, 2 weakly changes them, 3 continues linearly, and 4 uses the displaced tag. All power columns use the initial tag power denominator. Late averages use 81 observations. Time 161 means no crossing.
* sample rows give seed, substeps, mode, site index, initial tag norm squared, elapsed time, distance to the best tag mask and to the best total mask, then four power contributions (tag, surroundings, interference, total) at each of the original mask, best tag mask, best total mask and original site. The last four numbers give whole-field return fidelity, global and local amplitude distances from the unaltered reference, then conservation error.
* mark rows give seed, substeps, ε, minimum fixed and best retention, mean late fixed and best retention, mean late first-species power in the fixed mask, first error above .1, relative amplitude errors at 1,4,16,40,80,160 and maximum relative charge error. The first-species power uses Q as denominator. For ε=0 it is the full unaltered power.
