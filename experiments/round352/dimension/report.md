# R352. Does a local oscillator radiate differently in three dimensions?

**Yes, under a specified coupling.** Increase the inertia at one position, give it a single initial velocity and let the graph evolve freely. In three large dimensions the local damping rate becomes inversely proportional to the added inertia. Two, four and five dimensions give different powers. The 3D damping coefficient agrees with the value previously measured using an externally controlled pulse.

This advances the [R346 experiment](../../round346/dimension/report.md) in one respect. The field now determines its own oscillation frequency and subsequent radiation. We still introduce the inertia defect by hand. The unmodified graph has translation symmetry and this experiment does not show how a defect would form or why it must exist.

## One change to the dynamics

Keep the same free graph, five counters, twist and frequency law. As before, scale each direction by 3/D to fix total weight across dimensions. Observe the neutral field every four ticks, so the free stiffness is H=2(I−Z) with Z the cosine of the four-tick phase. The modified rule is

    M(uⱼ₊₁−2uⱼ+uⱼ₋₁) = −Huⱼ,      M=I+ρvv*.

Here ρ is the added inertia. A unit profile v specifies which local displacement becomes harder to accelerate. First v is a single site, equal over counter labels. There is no repeated forcing or friction term. The energy of the whole field stays constant. We ask how quickly the initial motion loses coherence at that site.

The [calculation](methods.md) solves for the local frequency spectrum in infinite volume. A narrow peak corresponds to a slowly decaying oscillation. Its predicted angular half width Γ gives a characteristic time 1/Γ in four-tick cycles. We also integrated the actual spectrum around that peak to test the prediction.

## What changes with dimension?

For a point defect, increasing ρ from 512 to 2048 gave the following powers in Γ proportional to ρ raised to that power.

* **2D** gave −0.509. A logarithmic static response modifies the limiting power of −½.
* **3D** gave −0.997, close to −1.
* **4D** gave −1.497, close to −3/2.
* **5D** gave −1.997, close to −2.

In 3D the characteristic times were approximately 27,316, 107,727 and 429,389 cycles for ρ of 128, 512 and 2048. The 3D effective radiation coefficient at the slowest resonance was 0.000935678, within 0.026% of the independently predicted slow-source limit 1/(4πc³)=0.000935435 from R346.

The 3D point spectrum at ρ=2048 put 99.20% of its weight in the numerical integration window. After one predicted damping time, the coherent return from this window was 0.36775. Even if every omitted component added in phase, the full return magnitude could change by at most 0.00804, apart from numerical error. This is compatible with exp(−1)≈0.36788. It does not imply exponential decay at arbitrarily late times. These are spectral calculations. We did not run trillions of time steps for the narrowest resonances.

## Which part comes from the source?

Changing the defect from one site to two neighboring sites accelerated together preserved the 3D exponent at −0.997. Accelerating the same two sites in opposition removed the leading long-wavelength coupling. The exponent became −1.997 in 3D and −1.496 in 2D. No tested dipole had the inverse-inertia scaling. Thus the 3D result requires that the local coordinate couples to a spatially uniform wave in the long-wave limit.

Ordinary point and dipole inertia cannot permanently trap a normal mode in this infinite graph. A more carefully chosen local profile can. Choose a target squared frequency parameter s*=0.01 inside the wave band. With δ a single-site displacement, take

    v = (H−s*I)δ / ||(H−s*I)δ||,
    ρ = ||(H−s*I)δ||² / [s*(⟨δ,Hδ⟩−s*)].

Then Hδ=s*Mδ exactly. The displacement can remain on that single site forever, even though freely propagating waves have the same frequency. This construction works in every tested dimension and requires a longer, signed inertia profile. On an independently evolved finite graph, the maximum error from the compact oscillation was 4.01×10⁻¹³ over 40 cycles. Changing the profile's target to .02 while keeping the original inertia reopened a narrow resonance. In 3D its estimated width was 1.38×10⁻¹⁰ per cycle. A long but finite run could easily confuse this resonance with permanent trapping.

## What would count as selection?

Among the tested point couplings, three directions alone give a finite, nonzero limit of ρΓ. A theory could use this as a selection criterion only if it independently requires local oscillators with that damping law. The graph allows different damping laws, and even exact trapping, without changing its counter multiplication. The next decisive step would be to derive the local inertia and its coupling profile from an autonomous bound state of the unmodified nonlinear field. Its oscillating total source might vanish. In that case the point criterion would be inapplicable.

[Protocol](protocol.md) · [Follow-up control](extension.md) · [Derivation and data key](methods.md) · Results (`results.txt`) · Pair profiles (`pairs.txt`) · Checks (`checks.txt`) · [Replay](replay.sh)
