# Arithmetic under the revised body-diagonal law

With the corrected weights and **no localized drive**, all 25 products decoded on the twentieth tick after the second input. All 11 omission tests abstained. The minimum active magnitude was $6.6540×10^{-8}$ and the largest omission magnitude was $2.70×10^{-19}$. At cutoff $10^{-9}$, the full series had 6,265 correct readings, 85 abstentions and no wrong labels over 6,350 active readings. All 2,794 omission readings remained below threshold. These repeated observations are deterministic.

## What was changed

The step is .19671567867310397 and physical spacing .2. The initial checker amplitude is 84.7944954564049. Write $c=1.0004/(12+8/75)$ for the body-diagonal coefficient, $w=.25+25c/9$ for each nearest axial link and $d=1-37c/9$ for each five-step axial link. The eight extra links have offsets $(±5,±5,±5)$ and no counter shift. Let q denote the twist coefficient on nearest Y edges. The checker and small-wave-number moment identities are

$$12(w+d)+16c=15,\qquad w/25+d+4c=1.01,\qquad w/625+d=8c.$$

[run.py](run.py) checks each identity with exact rational arithmetic. The last identity makes the quartic moment isotropic in the neutral dispersion. The first coefficient set supplied for this test was corrected after the first CPU run. It did not preserve the checker eigenvalue. The earlier trial is isolated in [the superseded protocol](superseded/protocol.md) and excluded from all scores.

## Why the reduction is exact

Use the R75 inputs. The first counter write adds $.01\cos(2π(z-by)/5)$ on the current initial slice, with the previous slice unmodified. Before tick three the second input adds $.01(-1)^{x+y+w}\cos(2π(5ax+y)/25)$. Both inputs and the checker are periodic with periods 10, 50, 2 in the three visible coordinates, respectively. The twisted edge uses only x modulo five. The body-diagonal displacements respect the same translations. The recurrence preserves these periods at every tick, so the entire no-drive computation reduces to exactly $10×50×2×5$ field entries for any box compatible with these periods. A localized force breaks the premise.

At a visible W slice, the detector projects onto the cosine of the internal residue and a complex first harmonic of $j$ at $y=5j$, summed over complete x and j periods. Its amplitude is independent of W parity because shifting y by 25 and W by one is a symmetry. The R75 measurement squares the complex projection M to eliminate its real sign and reads the nearest fifth root of unity, multiplying the resulting exponent by three modulo five. Since all W slices yield equal M, averaging their squares gives that same square.

For unit twist put $s=q^{-1}b$ modulo five. Map $(x,y,w,z)$ to $(x-s,y+5as,w+s-5as,z-by)$. This maps the solution with b to the reference solution with b=0 by pullback. It preserves the checker, matches both inputs and carries the Y increment to $q(x-s)$. Extra body diagonals shift y by a multiple of five, so their counter increments remain zero. On the detector comb z is unchanged modulo five and j is shifted by as. Consequently $M_{ab}=e^{2πias/5}M_{a0}$. Inverting x and y makes $M_{a0}$ real. This fixes the label whenever the magnitude exceeds threshold. The maximum covariance discrepancy over all three tested nonzero twists was below $2.81×10^{-14}$. At q=0 the same translation without the counter change is a symmetry for arbitrary s at fixed b, forcing zero projection for nonzero a.

## Controls

Twist | Target | Hits at 20 | Abstentions in all eligible readings at cutoffs $10^{-9}$, $2×10^{-10}$, $10^{-12}$
---|---|---:|---:
1 | ab | 25/25 | 85, 45, 0
2 | 3ab | 25/25 | 80, 30, 0
4 | −ab | 25/25 | 85, 45, 0
0 | zero with a=0 | 5/5 | 2, 2, 0

At q=0 all 20 nonzero-a pairs also abstained as predicted. No eligible label was misclassified at any listed cutoff. Detection of arithmetic in this particular representation persists under the weight revision. This exact symmetry calculation does not establish decoding under a localized source.

Run `python3 run.py` with a C++17 compiler. It checks the [protocol](protocol.md), compiles [wave.cpp](wave.cpp) in a temporary directory and rebuilds results.json (`results.json`).
