# A two-position signal even with matched adjacency

The experiment uses a pair of hidden vertices i,j at the same ordinary spatial site. They are the two-element subsets {5,7} and {3,7}, indices 26 and 21 in the enumeration. They remain adjacent after the switch. Their six common neighbors span ten edges in Graph I and nine in Graph II. Denote that edge-count change by Δe=−1. The [direct calculation](pair.py) applies the full neutral first kick in decimal arithmetic. The [certificate](pair_bound.py) uses a distinct reduction to rational bounds.

## Which terms can change?

Launch the same initial displacement h at i and j, repeated on all five counters at each position, with zero momentum. The field stays neutral. At the first kick g₀=1, and v=S=Tu. The γF term cancels −γRF. The remaining interaction is γT applied to the weighted sum of

    Q(x,y) = B(x)+B(y) (`x−y`) + B′(x)(x−y)²/2,
    B(x) = x/√(1+x²).

Here x,y stand for the two endpoint values of v. All powers of the hidden adjacency have the form αI+βA+δ𝟙𝟙ᵀ. In particular the triples for powers four and five are (96,40,720) and (320,176,8800). At a fixed ordinary site each endpoint value therefore depends only on membership in {i}, {j}, or one of the four classes t=(Aᵢₜ,Aⱼₜ) relative to i,j. Denote the two bits of a class by t₁,t₂. The class sizes and all contributions depending on just one hidden vertex are the same for the two graphs. This includes the entire linear and sextic force at this first tick.

The two hidden indices can enter jointly only when the outer T and the inner bond both move in W. The outer stride is one or five, the inner stride one or four. Starting from either displacement ±1 or ±5, the only inner destinations with nonzero initial filtered values are the original layer or the corresponding same-sign layer at ±5 or ±1. On the original layer v is supported only at i,j, whose adjacency to any class is fixed. Zero-valued endpoints contribute only a sum of weights. Hence the only remaining joint terms connect the same-sign layers at distances one and five through a fourth bond.

## Counting the joint terms

For t in the four non-singleton classes define sₜ=(+1,−1,−1,+1) in the order (00,01,10,11). Let Nₜᵤ count ordered hidden edges between classes. Relative to the six common neighbors, an edge count determines the other counts because every vertex has degree 12 and fixed common-neighbor counts with i and j. Equivalently, each row of the change in N has zero sum and zero dot product with both bit columns. These three constraints force proportionality to s. Symmetry and the 11,11 entry therefore give

    ΔNₜᵤ = 2 Δe sₜ sᵤ.

The certificate also enumerates these sixteen entries directly. Since class sizes and the identity contribution are unchanged, only the coefficient 40 multiplying A in A⁴ enters the fourth-bond difference.

With k,J,C,b as in [methods](methods.md), put

    xₜ = h k(t₁+t₂)/(12 C),
    yᵤ = h J[176(u₁+u₂)+17600]/(12⁵ C).

These are the filtered values at displacements one and five for non-singleton indices. The two directions and the ordered-edge factor give

    b Δu₁(i) = 4 Δe × .02 × γ × (.2 k/C) × (40/12⁴)
      × Σₜᵤ sₜ sᵤ [
          (k t₁/12) Q(xₜ,yᵤ)
          + J(176u₁+8800)/12⁵ Q(yᵤ,xₜ)
        ].

In the second line u₁ inside the coefficient means the first bit of class u. The quantity on the left is the first displacement difference, Graph II minus Graph I, times the strictly positive checker factor b.

## Verifying a nonzero sign

For a rational endpoint v set R(v)=1/√(1+v²). Expand

    Q(x,y) = [x(x−y)+(x−y)²/(2(1+x²))] R(x) + y(x−y) R(y).

The bracketed coefficient and every prefactor are rational for the stated decimal constants. An integer square root gives lower and upper rational bounds for each R(v) separated by 10⁻⁶⁵. Combining them with their signed coefficients bounds b Δu₁(i) strictly above zero at h=.5,4,7. At h=4 its value is about 4.47007×10⁻²⁶ with an enclosure width below 6.7×10⁻⁸⁴. Dividing by b gives about 4.45439×10⁻²⁶. The algorithm verifies the sign before using floating point to display the value.

The direct first-kick computations at 50 and 80 decimal digits agree with the reduction. A second adjacent pair, indices 26 and 25, retains ten edges among common neighbors and shows no first-tick difference. The pair 27 and 19 changes adjacency and is a separate marked control. pair.txt (`pair.txt`) columns are indices, strength, and changes at γ=0 and γ=.032 for each precision. The certificate output (`certificate.txt`) gives the ordered-edge censuses and the bounded matched-pair result.
