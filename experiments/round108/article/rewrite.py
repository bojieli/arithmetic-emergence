from pathlib import Path
s=Path('../../round101/article/article.md').read_text()
a=s.index('**TL;DR**')
s=s[:a]+'''**TL;DR** One simulated field can multiply numbers and generate a force whose source carries the answer, yet two waves moving at the same speed can accelerate differently, so the model fails a basic test of universal gravity.

'''+s[s.index('## 1. '):]
s=s.replace('The variable distance also reveals information about b through the meeting time. We tested that loophole in a revised model with one-step and five-step links. Five different separations took the same number of steps to cross. The receiver still read all 25 products at tick two.', 'The same construction extends to every odd modulus in the ideal logarithmic model, including composite numbers. Each modulus needs a different counter and launch. The signal weakens exponentially with distance. The numerical logarithm cutoff erases the weakest contacts starting at modulus 37.')
s=s[:s.index('**Missing references')] + '''**What if the sender is imperfect?** We let the phase vary across the three columns. The original reading recovered 161 of 600 products. We then measured a signal already present one tick after launch. If the three starting phases are α₀, α₊ and α₋, define D = 2α₀−α₊−α₋. The early signal gives approximately 5D, while the collision adds 2D to the product phase. Subtracting two fifths of the early reading recovered all 600 products. The receiver needed no lookup library.

A phase is measured only up to a full turn. Large errors can look like small ones. In one exact example, adding a fifth-turn per column when b = 1 makes every a give the same summed record through tick seven as a coherent launch with a = 0. No increase in numerical precision can distinguish those early records. Later interactions can separate them.

**Communication costs time.** In the earlier two-wave setup the field encoded the product within six ticks. A simulated receiver using local links and buffers needed 697–1,213 ticks to deliver the answer. Its memory, timing and calculations were supplied externally.

''' + s[s.index('## 5. '):]
s=s.replace('The update also defines a causal order.', 'The original update also defines a causal order.')
s=s[:s.index('We also tested a modified local force')] + '''We then compared packets moving at nearly identical speeds but different wavelengths. Without the source their trajectories agreed within 0.008 distance units. With it, one bent 4.59 times as much as the other.

After calibration, a common static geometry predicted only six of 35 additional bends within 20%. A calculation based on wavelength-dependent propagation predicted all 35. The field therefore produced a convincing spatial profile while the probes disagreed about its effect.

The clocks exposed a related problem. The external source changed the squared frequencies of two slow oscillations by nearly the same amount. For a small change this implies

    Δω/ω ≈ Δ(ω²)/(2ω²).

A lower-frequency clock then shifts more in fractional terms. A common change in the rate of time would shift both by the same fraction. We used that difference to design a revised rule.

## 8. Can the same rule generate a source and respond to it?

For this test we changed the interaction explicitly. At each position, average the five counter amplitudes. Call the part left after subtracting this mean w. Call the smoothed mean S. Write L for the weighted sum of differences between a site and its neighbors. The smoothing removes the alternating background. Add one term to the potential energy and use its negative derivative as an extra force.

    ΔV = −γ Σᵢ Sᵢ wᵢ (Lw)ᵢ,    γ = 0.001

Why this term? It makes the mean field sensitive to differences between neighboring waves. By the same differentiation it changes how those waves propagate through the mean field. We chose this interaction. Arithmetic alone gives no reason to prefer it.

**What generates the source?** Its spatial sum is γ times the sum of wᵢ(Lw)ᵢ. This is twice γ times the energy in spatial differences of w. Eighteen localized wave tests produced the predicted positive contribution with no external source. A wave with energy entirely in the mean has w = 0 and contributes nothing through this term.

**Does the answer itself add to the source?** The revised update still produced the correct product at tick two in all 300 primary trials, including controls with reversed or disabled counter shifts. It allows two links of influence per tick, and the launch used both one-step and five-step links.

We isolated the new source in those same records. Its first spatial Fourier component carried the correct product phase in all 300 trials when the detector knew the origin. Another 100 trials with new wavelengths and twists agreed.

But summing the source over space gave precisely the sum contributed by the two separate launches at that update. The interaction changed the spatial pattern without adding a product-dependent total. The two waves have different spatial frequencies whose cross term sums to zero. This does not establish that information has gravitational mass.

**What happens to the clocks?** In a weak, nearly uniform field, a mode with spatial eigenvalue λ approximately obeys

    ω² ≈ (1 − 2γS)λ,    Δω/ω ≈ −γS.

The calculated fractional shift at fixed momentum was within 0.2% of that prediction in all ten long-wavelength cases. Would this agreement extend to motion?

## 9. Do the waves experience one geometry?

A common geometry should describe clock rates and trajectories together. We tested a specific weak-field model in which local time runs at a factor 1−γS and spatial distances are unchanged. In units with limiting speed one, it predicts the acceleration along a wave’s direction of motion,

    acceleration / (γ × field gradient) = 1 − 2v².

At speed 0.68 that gives +0.0752. We evolved two weak wave packets in a prescribed gradient, reversed its sign, and compared both with free motion. We measured acceleration after the field stopped increasing.

![](art/axial.svg)

Both accelerations had the opposite sign from the prediction. These were simulations of small disturbances with a fixed background. The source could not react to the packets.

**Why did the clocks agree more closely than the trajectories?** A clock measures a frequency. Motion also depends on how that frequency varies with momentum. If ω is frequency and p is momentum, then

    velocity = dω/dp.

At a smooth minimum and maximum of the same periodic frequency curve, velocity is zero. A common fractional frequency shift pushes momentum in the same direction at both points. The curve bends upward at the minimum and downward at the maximum. The velocities therefore change in opposite directions. Any theory that gives observers a universal geometry must explain why they cannot use both kinds of waves as equivalent probes.

Changing the spatial update to improve its long-wavelength accuracy restored the predicted sign at 0.68 in the calculation. One mode failed again at 0.69. The revised spatial update also reaches much farther in one step.

## 10. Does the universe compute?

The strongest result is specific. In one model, the same interaction that changes the rate of a wave also creates a source whose spatial pattern records a modular product. The algebra predicts how reversing a path changes that product. The dynamics determine whether anyone can measure it.

The stronger hypothesis needs more. Our graph already has three extended directions. Its time step, nonlinear force and observer equipment were supplied. A concentrated wave can spread, and two probes can disagree about acceleration. The experiments use several preparations and rule variants. No single simulation has generated all seven physical properties from arithmetic.

The most useful next test is to let one localized wave generate a field and send two different clocks through it. Their measured rates and paths should follow from that same field without a separate calibration for each clock. This requires a source that remains localized and a way to distinguish its effect from waves returning around the finite space.

*These are mathematical calculations and simulations. They provide no direct observation of the microscopic structure of our universe.*
'''
Path('article.md').write_text(s)
