# Recovering a product from a residue-summed detector

Use the unchanged round 38 real field on the 10 by 10 by 5 by 9 graph. With $a,b=0,\ldots,4$ and $T=\max(a,b)$, inject a unit pulse at $(a,0,0,0)$ at tick T−b and a reference at visible position $(0,b)$ at tick T−a, both at W=0. Read the sum over the five hidden positions at $(a,b)$ at T+1. Injection adds to the current field. Each trial starts from zero.

## Mechanism

The first pulse moves along Y and arrives at residue ab modulo five. The reference moves along X and keeps its residue. Shortest paths on these axes are unique for these lengths. Source separation a+b prevents earlier interaction. The two contributions first meet at tick T. At T+1 the only mixed term at the detector is the local logarithm. For matching positive front amplitudes x and y, its excess over separate launches is
$$
.008[x\log(1+y/x)+y\log(1+x/y)].
$$
It vanishes for disjoint residues. Vary the unit reference through five positions and select the largest reading. This gives 25 of 25 products. Switching off the internal shift gives 9, parity gives 13 and reversed orientation gives 9 under the original scoring. The linear wave gives no contrast and abstains on every product.

## One reading

Launch all five reference amplitudes (.1,.3,.5,.7,.9) together. The mixed term is strictly increasing in the amplitude of the matching reference. For a single input of amplitude s traveling d steps the next reading after arrival is
$$
s(.04)^d\sum_{i=0}^d [1.72+.008\log(s(.04)^i)].
$$
Each term represents one extra onsite step. Add these baselines and the five possible excesses for $x=.04^b$, $y=s(.04)^a$. The decoder selects the closest of the five predictions without taking the product of the operands. Full sparse field evolution gives 25 of 25 correct. Equal reference amplitudes remove all distinction. The smallest separation is $3.33\times10^{-9}$. With independent Gaussian readout errors of standard deviation $10^{-8}$ the single reading gives 21,694 of 25,000 correct versus 24,925 with five readings.

The preparation uses addressable residues, synchronized launches, calibrated gains, known side lengths and a specified force law. The detector sums signed amplitudes. These results concern finite modular multiplication, with repeated noise trials on the same inputs. Run python3 run.py.
