# Letting the clock affect its surroundings restores concentration

The two [R1242 preparations](../../round1242/binding/report.md) start with a depression in the mean field. Holding it fixed can trap waves. Letting the depression evolve freely while the waves continue to feel it removes nearly all the concentration by time 768. Restoring only the response of the mean to the waves recovers sustained concentration for both preparations. The result holds for these radial initial conditions and duration.

## Intervention

Write X=ρ+y where ρ is the arithmetic mean of the 25 components and ⟨y⟩=0. In each reduced run the oscillations obey

    y_tt = .95 Δy − ρ² M y.

Use ρ=1 for vacuum, ρ=ρ₀ for the fixed case, or evolve ρ from ρ₀ with zero initial velocity. In the released case use a free wave for ρ. In the subsequent feedback test use

    ρ_tt = .95 Δρ − ρ ⟨y M y⟩.

This is the variational response of the potential ρ²⟨y M y⟩/2. It leaves out the cubic and quartic terms in y from the complete potential. In the code the scalar evolution uses the separate array bg=r(ρ−1). The 25 oscillating components also contain an inert common free solution, removed by differences and mean subtraction. Only bg enters the mass term and the scalar energy diagnostic. For feedback the reported total adds the kinetic and gradient energies of bg to the nonneutral energy. Use the same radial quadrature, time step h/4, radius 24 and half-unit cadence as in R1242. The full system column uses those archived runs, including its original potential.

## Minimum fraction of launch nonneutral energy inside radius 24 through 768

| Preparation, h=.5 | Vacuum | Held | Released | Feedback only | Full |
|---|---:|---:|---:|---:|---:|
| Envelope | .00556 | .79996 | .00569 | .60392 | .55264 |
| Gaussian | .00625 | .76716 | .00635 | .77512 | .77769 |

Relative to instantaneous nonneutral energy the feedback minima are .59140 and .77497. Relative total energy drift in this conservative reduced run is below 3.3×10⁻⁸ on the fine grid. The coarser grid changes the feedback minima by less than .0027. The released baseline allows work on the oscillations by the prescribed background. Results also hold with the current denominator. Its mean depression at the first grid site falls below 10⁻¹¹ in magnitude by time 128, while the responding field retains a depression of at least .10 there at 128 and 768.

This identifies a sufficient feedback mechanism in these experiments. The scalar source depends only on the quadratic form in the excited modes. It does not require noncommuting generators. No conclusion about asymptotic binding, formation, nonspherical stability or timekeeping follows from the retention test.

[Initial design](protocol.md) · [Feedback extension](feedback.md) · Controls (`scores.csv`) · Feedback scores (`feedback.csv`) · [Replay](replay.sh)
