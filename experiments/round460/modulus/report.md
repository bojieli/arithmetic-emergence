# R460 — Does a larger counter protect finite-arithmetic matter?

**Yes for a weak charge observable, with no comparable protection for radiation from a fixed low harmonic.** In the original interaction with odd prime p, the first field departure from the integer-charge lift moves to higher order with p. In contrast, the second harmonic can already carry energy away without violating lifted charge. A driven Gaussian test has a nonzero leading radiative coefficient even as p grows through 389. This measures a channel, not the lifetime of a self-consistent object.

## Common units, different observables

Use the y,w independent sector, common vacuum X=1. In counter k the x block is Hₖ=Mₖ/mₐ², where 8Mₖ has diagonal 4−2cos(2πkx/p) and nearest-neighbor entries −1. The parent a=1 or 2 has lowest mass mₐ before rescaling. Time and length are measured in 1/mₐ and squared frequencies in mₐ². Normalize the lowest parent eigenvector u to unit RMS over x. Write A for the complex Fourier coefficient multiplying u. The peak real oscillation is 2A max |u|. Increasing p changes the internal spectrum and mode profile, not the external volume.

Let s(k) denote the centered representative in [−(p−1)/2,(p−1)/2]. A quartic in orig has signed sum 0 or ±p. The lift averages V with its image under Xₖ→(−1)^s(k) Xₖ and removes exactly the ±p terms. This coincides with rev at p=5. The lifted charge used here weights each positive mode by its signed index, twice R406's convention. It is a diagnostic in orig.

## Unforced finite cell

Start with only the vacuum and Xₐ=A u, Ẋₐ=−iXₐ plus conjugates. Evolve orig and lift at zero spatial momentum through T=2. Measure the RMS field difference and absolute change in the integrated lifted charge. The powers below compare A=.01 and .005 for the field and .0025 and .00125 for charge. No rate is inferred from this short experiment.

| a | p | mₐ | first wrap n* | field exponent | charge exponent | predicted charge exponent |
|---|---|---:|---:|---:|---:|---:|
| 1 | 5 | .359436 | 3 | 3.0025 | 5.0112 | 5 |
| 1 | 7 | .315574 | 4 | 3.9932 | 7.0036 | 7 |
| 1 | 11 | .257683 | 6 | 5.9966 | 11.0073 | 11 |
| 1 | 13 | .238387 | 7 | 6.9990 | 13.0141 | 13 |
| 2 | 5 | .415627 | 2 | 2.0123 | 4.0014 | 4 |
| 2 | 7 | .399238 | 2 | 2.0016 | 4.0000 | 4 |
| 2 | 11 | .348478 | 3 | 2.9995 | 5.9998 | 6 |
| 2 | 13 | .325829 | 4 | 3.9975 | 7.9998 | 8 |

The perturbative selection argument counts insertions of the parent and its conjugate. An order b term can carry at most ab in absolute unwrapped index. All internal sums are centered below

    n* = floor((p−1)/(2a)) + 1.

At n* the all-positive path wraps, forcing a field the lift omits. The power counts give lower bounds on first appearance. Numerical nonzero coefficients verify them for the tested starts.

For charge change contract the fields with the ±p vertices. For a=1 at least p insertions are needed by the triangle inequality. For a=2, terms with net parent number difference nonzero require at least p insertions, since 2 is invertible mod p. Below p the net difference must be zero. To reach a ±p vertex at least one input must have wrapped, requiring ≥n* net parents of one sign and as many of the opposite sign to cancel. Thus the earliest order is 2n*, less than p in all four examples. The measured exponents match. Divide by A² to obtain the corresponding leading order of the fractional charge change.

Control details. finite.py uses explicit cyclic convolution and the sign projector. At dt=.00625 the lift conserves charge to better than 4×10⁻¹⁵ relative. Direct charge subtraction in orig loses precision at high p. torque.py independently accumulates the work of the ±p vertices alone, using ordinary integer sums before folding. The velocity-Verlet change of charge at each kick is exactly the force torque times the kick duration, since the drift torque vanishes. Halving dt from .0125 to .00625 changes the last fitted charge exponents by less than .0001. At p=13,a=1,A=.00125 the inferred change is 5.57×10⁻³². This is a calculation of the weak terms in isolation, far below what subtraction of total charges can detect. An initial zero-background run accidentally omitted X₀=1. Retained in zero.py and zero.txt, it has a cubic-only force and different exponents. It is excluded from the table.

## Escape channels in physical space

Separately drive a real Gaussian with positive-frequency component A u exp(−r²/2R²) exp(−iωt) in counter a, keeping X₀=1 at zeroth order. Spatial dimension is three. Use R=3.2 and ω=.95 unless specified. Unlike an unforced profile, this imposed source supplies energy. The leading coefficient for each positive harmonic uses only positive parent insertions. At second harmonic, the source vector is

    S = u Hₐ u + H₂ₐ(u²)/2 = u² + H₂ₐ(u²)/2,

where the first product is pointwise outside the linear operator. For eigenvector vⱼ of H₂ₐ with gap gⱼ<2ω define kⱼ=√(4ω²−gⱼ²). Outgoing flux is P₂=C₂ A⁴ to leading order with

    C₂ = (8π/p) 2ω Σⱼ kⱼ |(vⱼ·S) √π R³ exp(−kⱼ²R²/4)/4|².

The factor 8π uses positive complex Fourier coefficients and their conjugates. The Gaussian integral is exact in the linear vacuum response. The discrete outgoing radial solver at h=.0125,L=80 reproduces every C₂ below within .017%. Errors decrease by factors near four on successive halvings, as expected for the second-order radial stencil.

| a | p | s(2a) | lightest g | C₂ at .95 | C₂ at .99 | lifted charge at vertex |
|---|---|---:|---:|---:|---:|---|
| 1 | 5 | 2 | 1.1563 | 13.79 | 3.23 | conserved |
| 1 | 7 | 2 | 1.2651 | 7.65 | 1.76 | conserved |
| 1 | 11 | 2 | 1.3524 | 18.83 | 4.34 | conserved |
| 1 | 13 | 2 | 1.3668 | 24.52 | 5.66 | conserved |
| 2 | 5 | −1 | .8648 | 115.04 | 3023.23 | broken |
| 2 | 7 | −3 | 1.0437 | 546.48 | 152.02 | broken |
| 2 | 11 | 4 | 1.1892 | 9.16 | 2.12 | conserved |
| 2 | 13 | 4 | 1.2407 | 9.53 | 2.19 | conserved |

For p=5,a=2 a heavier even channel opens at ω=.98363468. Multiplication by m₂ gives .408825, agreeing with R447. In the .9000 to .9990 scan with spacing .0001, C₂ rises from a minimum 35.37 to 3318.16 near .9962. This is a form-factor peak after a channel threshold, not evidence of a pole. For p=7,a=2 the opening near .89079 already occurred before the scan, and the maximum is near .9048. The lowest gap misses this behavior.

There is an additional energetic warning. The lifted free energy per signed charge, minₖ gₖ/k for k positive, in these units falls from .578 to .284 for a=1 and from .500 to .208 for a=2 as p rises from 5 to 13. A putative parent with E/J near .95/a thus loses the free-wave energetic obstruction even in the lift, except for a=2,p=5. New species allow charge-preserving emission.

**Rejected extrapolation.** escape.py recursively solves the vacuum radial response to positive harmonics through n*. At each n use the coefficient of X H(X²)/2 after removing HₙₐXₙ, diagonalize the block and apply a discrete outgoing or evanescent exterior to rXₙ. Quadratic products of previously radiated fields extend beyond the core. Higher-order flux can depend strongly on truncating these products at the boundary. For example p=13,a=1,n=7 at h=.025 gives 22.06 at L=80 but 2.55 at L=320. The file also flags cancellations where internal work and boundary flux disagree. Do not use those higher-order coefficients to predict lifetimes. The Gaussian n=2 calculation avoids the tail issue entirely.

## Large-prime test at fixed weak peak

Counter a at fixed a≪p has a Harper well near zero approximated by −∂ₓ²+(2πa x/p)² before the factor 1/8. Its lowest gap squared is approximately 2πa/(8p); the gap ratio for 2a approaches √2. Squaring the Gaussian well ground state gives the spatial shape of the 2a ground state. The normalized source then has finite overlap with an open channel for ω>1/√2. This asymptotic reasoning is checked against the discrete operator.

Because max |u| grows approximately as p^(1/4), a fixed RMS A need not remain weak at arbitrarily large p. Compare at fixed small B=A max|u|, the peak complex coefficient. The quadratic parent energy is E=A² π^(3/2)R³(1+ω²+3/(2R²)) for a ground mode. The leading P₂/(E B²) contains mean(u⁴)/max(u²)→1/√2. With g→√2 the Gaussian formula predicts **.025421** in the specified parent units.

| p | a=1 gap ratio | a=1 P₂/(E B²) | a=2 gap ratio | a=2 P₂/(E B²) |
|---|---:|---:|---:|---:|
| 47 | 1.4023 | .02123 | 1.3902 | .01769 |
| 97 | 1.4085 | .02330 | 1.4027 | .02135 |
| 193 | 1.4113 | .02433 | 1.4085 | .02329 |
| 389 | 1.4128 | .02488 | 1.4114 | .02434 |

The a=2 well doublet becomes numerically degenerate. This table uses projection of a point at zero onto the lowest a states. At p=389 the projection of a uniform vector yields the same peak-normalized coefficient to printed precision despite a factor two difference at fixed RMS. The finite-p table above uses the actual lowest eigenvector. For mixed states the script uses the full Hₐ in the energy and source.

The large-p sequence considers the leading weak coefficient first, then increases p. It does not bound all higher-order terms uniformly. Each p also has its own spectrum. Increasing the external box does not implement this limit. Weak binding with R growing can reduce radiation via the exponential Fourier factor, independently of the charge symmetry. The next useful test is a self-consistent mixed-harmonic profile under orig that measures unconditional outgoing energy at fixed peak, size and parent mass, tracking any need to change those three quantities to reach a long-lived limit.

## Replay

Run sh replay.sh in this directory. The Python path is recorded in host. The script compares all six regenerated files against the archive. Finite and torque runs use the same initial conditions and independent charge diagnostics. Gaps, open-channel counts, raw sensitivity tests, and the weak-amplitude ladder are in the matching .txt files.
