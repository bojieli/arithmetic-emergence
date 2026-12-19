# R359. Does the three-dimensional damping result survive conserved matter?

**For a breathing cloud whose source is its conserved density, the answer is no.** The same failure occurs for its total energy density. A local nonlinear response can recover the three-dimensional result when the cloud keeps its size. It loses that result when slower clouds are also more dilute.

This changes the interpretation of the [point-oscillator experiment](../../round352/dimension/report.md). A finite, nonzero slow radiation coefficient in 3D requires the total oscillating source to remain nonzero as the oscillation slows. A moving, localized object need not meet that condition.

## What produces the wave?

We used an exact breathing solution of a Schrödinger field in a harmonic trap. Its density is a Gaussian whose variance oscillates about R² at frequency Ω. The total action is one at every time. The total matter energy is also constant. We prepared the oscillation once. The matter equations supply its subsequent motion.

We calculated the wave power that these sources would emit into the [R344 graph](../../round344/dimension/report.md) at weak coupling. We used the same neutral dispersion and total-weight convention in two to five dimensions. The trap and coupling are explicit additions. The calculation gives the leading radiation response, without simulating feedback on the cloud or deriving a self-bound state in the original graph.

The radiation coefficient η measures work per squared rate of change of the breathing coordinate, in the slow limit. In the point experiment it varied as Ω^(D−3) in D large directions. This gave a constant in 3D. Here the spatial distribution of the source also changes.

## What conservation removes

A wave at frequency Ω samples the spatial transform of the source at momentum magnitude approximately Ω/c, where c is the wave speed. At zero momentum that transform is just the integrated source. For a conserved density its oscillating part is zero. Reflection symmetry about the cloud center also removes the term linear in momentum. For small breathing amplitude the first surviving term is

    v(p) = −R² |p|² exp(−R² |p|²/2).

Radiated work contains |v|². For a fixed radius this supplies four additional powers of frequency. The measured radiation exponents for D=2,3,4,5 were **3, 4, 5 and 6**. The normalized total energy density and the square of the density divided by its spatial integral gave the same exponents. A control with a varying total source reproduced the original exponents −1, 0, 1 and 2.

There is a second way to make this oscillator slower. Keep the particle mass fixed and weaken the trap. Then R grows as Ω^(−1/2). The measured exponents for conserved density became **1, 2, 3 and 4**. Every tested dimension gives a vanishing coefficient on both routes.

## Can a nonlinear response restore the 3D result?

Let ρ be the action density. We tested a local source

    J = ρ + ρᵠ/(q ρ*^(q−1)),     q = 2 or 5,

using a fixed reference density ρ*. The oscillating spatial integral of the second term generally differs from zero even at fixed total action. This is a test of source dependence. The fifth power here acts on the matter density, whereas [R350](../../round350/source/report.md) studied a field self-interaction.

At fixed R=8, the 3D coefficient approached 0.00026309 for q=2 and 0.00004310 for q=5. The ordinary monopole control approached 0.00093544. Slowing the oscillation at fixed radius retained a finite response for all three.

At fixed mass, the density falls as the cloud spreads. At Ω=2⁻¹⁸ the 3D response was 2.33×10⁻¹⁵ for pure density, 2.60×10⁻¹⁵ with the quadratic term and 2.33×10⁻¹⁵ with the fifth power. The extra monopole becomes too weak to maintain a finite coefficient. Normalizing the coupling separately for each radius would hide this effect.

## Why a missing line does not establish trapping

With a negative fifth-power contribution, the two parts of the source can radiate almost equal waves of opposite phase. In a 3D control with a 20% variation of the variance, we adjusted the frequency to 0.132850668 radians per four-tick cycle. The outgoing power at that frequency fell below 10⁻¹⁵ of the ordinary density's fundamental power in the numerical integral. The **second harmonic alone still emitted 38.83%** of that reference power. The cancellation was specific to one line. We did not calculate total power in all harmonics.

## What this means for dimension

The measured damping depends on the number of large directions, which conserved quantity drives the field, and how the size and strength of a physical source change as its frequency falls. The three-dimensional coefficient of R352 is a property of one type of coupling. It does not yet explain why the graph should form three large directions.

The next test needs a bound state in the same microscopic theory as the radiated field. Its actual interaction must determine which source oscillates and how its total strength scales. A conserved total energy alone does not guarantee that the field couples to that energy.

All computations ran on cloudml. Independent evolution of the matter width and radial integration reproduced the first two harmonic amplitudes within 7.7×10⁻¹⁴ absolute error on the checked inputs. The bare lattice response agreed with the independent R352 spectral series within 4.1×10⁻¹⁰ relative error across dimensions.

[Protocol](protocol.md) · [Follow-up](followup.md) · [Derivation](methods.md) · Results (`summary.txt`) · Checks (`checks.txt`) · [Replay](replay.sh)
