# A visible label can move without a noncommuting algebra

Changing how a detector labels the counter can change how much it observes. A pair of commuting moves can make the full free field recoverable from fewer counter labels than the noncommuting moves used in this research. A different test is required to detect the effect of taking spatial moves in opposite orders.

## A matched coordinate control

Let X advance the first spatial coordinate x. Let Y advance y and add f(x) to a counter z modulo five. On a grid with y period divisible by five the change z′=z−y maps f=1 to f=0. This is a permutation of the model's coordinates. Holding z fixed samples a different position-dependent label in the primed grid. Transforming the detector with the coordinates leaves every observation identical.

With f=0 even four fixed labels cannot determine the missing label of an arbitrary free field. With f=1, three fixed labels recover the state in four consecutive ticks. Any two distinct labels suffice in six. By comparison, the magnetic model f=x needs three labels for guaranteed recovery across all boxes, as shown in R288. The comparison therefore depends on whether the measurement follows the same physical variables.

For the f=1 proof, let U denote the Y move including the counter shift, and let D=U+U⁻¹. All other terms in the free evolution preserve labels and commute with D. The time recurrence therefore recovers the measured columns of Dq using one additional time on either side. Applying the same procedure twice and subtracting 2q recovers the measured columns of (U²+U⁻²)q. For three labels, each missing entry has a visible Y neighbor whose other neighbor is also visible, so the first step already recovers it.

More generally, for odd counter modulus m, take the longer step to be m and use two observed labels u,v. With m+1 ticks, the same recurrence recovers Uʲ+U⁻ʲ on both central slices through j=(m−1)/2 by the Chebyshev relation. In a null observation the two entries on either side of each visible center sum to zero. Hence a zero at a known label forces a zero at its reflection about either observed label, for all spatial coordinates. The two reflections compose to translation by 2(v−u). If v−u is a unit modulo m, all labels are reached. If g=gcd(m,v−u)>1, the spatially uniform free profile sin(2π(z−u)/g) vanishes on both observed labels and remains invisible because D acts by scalar multiplication. Exhaustive tests for odd m=3 through 25 count 1,378 distinct mask pairs, 188 of which fail the unit condition. The arithmetic of common divisors here comes from a commuting twist.

## What the two orders reveal

The two length-two paths from (x,y) to (x+1,y+1) end at labels differing by f(x+1)−f(x). Launch a localized scalar impulse in one label and read every label at the corner. For free signed amplitudes h, the concentration Σ h²/(Σh)² equals one when the moves commute there, and one half whenever the labels differ. Relabeling the launch and readout does not change this result. The same corner test detects the affine rule f=x and a nonaffine permutation alike. In the latter case the local shift need not be constant.

The nonlinear R250 impulse test used the four specified connection rules, two refinements, three amplitudes and four corners. The largest errors relative to peak free corner amplitude were 1.87×10⁻¹¹ at amplitude .001 and 3.40×10⁻¹⁶ at amplitude 10⁻⁷. This signed derivative experiment uses a label-resolved local launch, a zero predecessor, a detector bank, and sign-paired preparations.

## Why all directed rectangles remain ambiguous

For f(x)=a x+b the counter displacement around an ordered rectangle of side lengths r,s is ±a r s modulo five, depending on orientation. A sum over all paths loses information about this order. For a path with r positive X moves and s positive Y moves, write nᵢ for the number of Y moves taken in the ith column. Each weak composition of s corresponds to exactly one path. Its counter increment is Σ nᵢ f(x+i). Thus the final histogram depends only on the multiset of the visited column values.

For any permutation f of the five residues repeated periodically, the columns consist of full cycles plus a subset of distinct remaining residues. Every subset of a given size is related to any other of that size by an affine map of the labels. This is immediate for one or two residues, and follows by complements for the rest. The histogram is therefore permuted by an affine map too, since Σ nᵢ=s is fixed. The sorted histograms agree for every directed rectangle, including those of a nonaffine rule. We checked all 153,600 cases with 0≤r,s≤15, every starting column and every permutation. These are counts of directed paths. Longer rectangles need not correspond to earliest arrivals when fifth steps are present.

## Closed returns separate the rules

Count ordinary horizontal and vertical nearest steps that return to their starting position and label. Through length seven, all 120 permutations agree. At length eight all 20 affine permutations give 2,156 returns at every origin. Each of the remaining 100 gives 2,140, 2,144 or 2,148 depending on the origin. A constant f gives 4,900. Oppositely oriented adjacent plaquettes illustrate the extra information. The counter shift cancels if their two local increments agree. The finite enumeration establishes separation on this family alone.

In the free R250 recurrence with both link lengths, on side 15, the difference between the affine return and a permutation return at tick eight is exactly the difference of these counts times (.04K)⁸. To see this, move every fifth step and W step to the end of the word. They commute with the transverse nearest steps. Any shorter transverse word closing in space must return modulo five in X,Y. Zero net displacement gives equal counts through seven. A net displacement of five requires at least five steps on one axis. At most one opposing pair on the other axis can occur. For five X steps, the two Y shifts cancel exactly when their columns agree modulo five. For five Y steps, a pair of opposite X shifts divides those Y steps between two distinct column values and cancellation requires a multiple of five on either column. Neither condition depends on which permutation was used. A transverse word of length eight alone must have zero net displacement to close on the side-15 grid.

The three high-precision comparisons give contrasts between 1.90×10⁻¹⁶ and 3.81×10⁻¹⁶ at d=1, decreasing to 2.90×10⁻²¹ through 5.81×10⁻²¹ at d=2. They are tiny compared with the raw return amplitude. An exact difference need not be a useful experiment at finite precision.

Run sh replay.sh with Python 3 for the exact enumeration, high-precision free returns and nonlinear scores. FULL=1 sh replay.sh regenerates the signed nonlinear data using Clang C++17.
