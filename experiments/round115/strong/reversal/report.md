# How the mean reverses under a positive force

The observed mean and the direct interaction have different signs for part of the run. After seeing this in sparsely sampled records, we [specified](protocol.md) a mechanism check. We repeated three trajectories on 320²×640 with the positive-bond law, measuring the force terms at every tick without feeding the results back. All common recorded quantities matched exactly. The second-difference force identity closed to 6.4×10⁻¹³ absolute. The response reconstructed across all 1,600 ticks closed to 1.33×10⁻¹⁰.

Let X=mean u, U=Pu, B the signed even-site checker, f the onsite force and a=f′(B). Angle brackets denote volume and counter average. The checker has zero mean. The spatial Laplacian sums to zero, as does the charged part of the added force. Define g(X)=½[f(B+X)+f(−B+X)]. At each observed tick the exact mean forcing is aX plus four terms.

| Term | Instantaneous definition | Contribution to X at tick 853, γ=.001 and width 9.5 |
|---|---|---:|
| Direct source | γ⟨b′M⟩ | +43.40128 |
| Uniform neutral nonlinearity | g(X)−aX | −7.52433 |
| Spatial variation of U | ⟨f(U)⟩−g(X) | −16.27697 |
| Counter variation | ⟨f(u)⟩−⟨f(U)⟩ | −20.44350 |
| Sum | | −.84352 |

We propagated each forcing separately through the linear recurrence yₙ₊₁=(2+.04aₙ)yₙ−yₙ₋₁+.04Fₙ with zero initial slices. The table gives **accumulated displacements**, whose signs can differ from instantaneous forces. The four sequences F are evaluated on the same full trajectory, so deleting a row would not predict a modified nonlinear evolution. This decomposition uses the homogeneous checker tangent as reference.

## What can and cannot cause reversal

For 0<X<|B|, the uniform nonlinear term is negative. Indeed g′(X)−a=.1 log(1−X²/B²)<0, with odd symmetry for X<0. In these trials |X| stayed below |B|. We expected the two neutral nonlinear terms together to outweigh the direct source. **This forecast failed.** At tick 853 they still leave +19.60 before the counter variation contribution. The negative coupling control reversed all four signs almost exactly. Both trials first crossed sign at tick 759. At width 6 the positive trial crossed at 1,020. The predefined search interval 700–1,100 ended while the curve was falling, so its minimum is a boundary observation. A subsequent full-record check places the trough at 1,158 with X=−.878.

The direct source alone in this linear decomposition retains its sign for a mathematical reason. Evolve the homogeneous tangent e with e₋₁=e₀=1. It remained between .9999999999999 and 1.003522 on the recorded checker. Then

    Wₙ = eₙ₋₁ yₙ − eₙ yₙ₋₁,
    Wₙ₊₁−Wₙ = .04 eₙ Fₙ,
    yₙ/eₙ − yₙ₋₁/eₙ₋₁ = Wₙ/(eₙeₙ₋₁).

Since the direct source has the sign of γ, its signed response divided by e is increasing. This conditional proof uses measured tangent positivity only over the tested interval. The result explains why source positivity cannot be inferred from the displacement alone.

Recompute using `python3 run.py`. [GPU replay](../replay.md).
