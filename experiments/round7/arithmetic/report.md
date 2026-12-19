# When does the output become a reusable number?

**Result.** A rectangular walk computes a product. Feeding two product outputs straight into another fixed group word cannot multiply them. This separation is exact even with arbitrary fixed group constants, composite moduli and unlimited word length. The missing resource is an operation that turns a central displacement into an active instruction or a horizontal path.

## Four experiments on one graph

Take X to increment x. Take Y to increment y and add x to z. W increments a separate coordinate w. The first three coordinates are integers. The last is in $C=\mathbb Z/p$ for $p\ge2$, or in $\mathbb Z$ for infinite memory. A lowercase letter reverses the corresponding move. Words are executed left to right. Let $[U,V]=UVU^{-1}V^{-1}$ and $Z=[X,Y]$. It increments z by one at every starting vertex. Its powers form the commutator subgroup, a central subgroup distinct from the full center.

|Input interface|Program|Central output|
|---|---|---|
|Two central shifts|$Z^a Z^b$|$a+b$|
|Two horizontal paths|$[X^a,Y^b]$|$ab$|
|Two central shifts|$[Z^a,Z^b]$|0|
|A central shift and a signed repetition instruction b|Repeat $Z^a$ b times|$ab$|

In a rectangle the forward Y block sees horizontal coordinate $x+a$, and the backward block sees x. The difference is $b(x+a)-bx=ab$. Equivalently conjugating $Y^b$ by $X^a$ appends $Z^{ab}$, and the inverse path cancels the original displacement. Conjugating a *central* input by any element leaves it unchanged. For example, at period 12 the 3-by-4 rectangle ends at the origin because twelve central units vanish. This is the correct modular product and a concrete zero divisor. Commuting any two central outputs gives zero even when their desired product is a unit.

The fourth row is valid repeated addition with an external control count. It uses a variable program length or a loop controller. An explicit word spelling b by b copies is a different resource from an opaque displacement $Z^b$. Horizontal representatives for residues may also differ by multiples of p. Their rectangles have the same endpoint in C while their costs and intermediate paths need not agree. At p = 1 all tests collapse to the one-element ring.

## Fixed-word impossibility and an exact benchmark

Fix a group word W with two unknown inputs, inverses and any fixed constants. For central inputs U and V move all occurrences to the front. Then

$$
W(Z^a,Z^b)=Z^{ua+vb}g
$$

where u and v are signed occurrence counts and g is the product of constants in order. A correct output at zero requires g to be identity. Even permitting a fixed offset, the z coordinate of the result is affine. Its mixed difference on $(0,0),(1,0),(0,1),(1,1)$ is zero, whereas the product has mixed difference one. This excludes every nontrivial p, prime or composite, and infinite memory. The statement also covers a finite straight-line circuit using just group operations, since it expands to a word. It assumes no data-dependent branching, no conversion of states into programs and the usual central readout. Even a decoder that sees only one final group endpoint cannot make multiplication factor through a single linear form. If a nonzero translation $(r,s)$ preserved the product everywhere, then $as+br+rs$ would vanish identically, forcing $r=s=0$. But every map $(a,b)\mapsto ua+vb$ has nontrivial kernel, for instance $(v,-u)$ unless both coefficients vanish.

For a uniform ordered pair of residues, the exact best success probability of any affine predictor is

$$
\frac{1}{p^2}\sum_{a=0}^{p-1}\gcd(a,p).
$$

Indeed $ab=ua+vb+c$ is equivalent to $(a-v)(b-u)=c+uv$. For each first factor x the congruence $xy=t$ has at most $\gcd(x,p)$ solutions, and all maxima hold simultaneously for t = 0. For prime p the numerator is $2p-1$. The formula counts matches with an affine output and does not bound a nonlinear decoder's partial success. Uniform randomized mixtures of fixed word strategies cannot exceed this average under the same independent uniform test distribution.

|p|Best affine matches|All pairs|
|---:|---:|---:|
|2|3|4|
|5|9|25|
|8|20|64|
|12|40|144|
|25|65|625|
|30|135|900|

## What is intrinsic and what a frame supplies

The additive group C has a canonical ring of additive endomorphisms. Each endomorphism is multiplication by one scalar, determined by the image of any cyclic generator. Pointwise sum and composition of these functions yield scalar addition and multiplication. The scalar k acts as repeated addition, independently of generator choice. The ring is canonically the integers or the residue ring, as determined by its characteristic in this cyclic case. This does not by itself identify each element of C with an endomorphism. That last step needs a chosen generator e as unit. In coordinates relative to e, $x=ae$ corresponds to the map sending e to x. Changing the unit to $ue$ changes the old-coordinate multiplication of x and y to $u^{-1}xy$. Unless there is only one possible generator, a choice matters. With periods 1 and 2 the unit is unique.

There are three levels of symmetry.

* With only the additive group, generators differ by any unit modulo p or either sign over the integers.
* Even the abstract full bridge group permits all those finite units. Given a unit a and an integer inverse b modulo p, set $k=(ab-1)/p$. The mapping $(x,y,w,z)\mapsto(ax+pw,y,kx+bw,az)$ respects the multiplication law since the area cocycle is x times the next y, and the extra term is divisible by p. The x,w block has determinant one, and scaling z by a is invertible. This maps Z to its ath power. It usually sends edges to long words.
* With primitive adjacency visible, the elementary signed frames offer only signs on Z. W edges belong to four simple squares through the edge and X or Y edges to two, because a planar unit square does not close for $p\ge2$. Among signed choices of the two transverse axes, swapping axes or reversing one sends Z to its inverse. Reflections of the full graph realize both signs, which coincide at p = 2. In the infinite case the same reflections apply. A graph-compatible frame that also acts as a group automorphism must permute the six unit generators and preserve those square counts, hence can give no further units. This last bound is for generator-preserving group automorphisms. It does not assume an arbitrary anonymous graph decoder already knows the group law.

An operational consequence is that the central subgroup can be given an internal product once a signed axis frame and a lifting protocol are installed. For instance, repeatedly apply the unit central step from the origin until the target is reached, recording a horizontal step in a separate register each time. This halts on the finite subgroup. For infinite signed inputs, search both directions in increasing radius. Apply the rectangle using the two resulting horizontal registers. Equality detection, writable registers and variable time are extra operations. The no-go theorem specifies exactly why such a conversion matters.

## Numerical scope

Run python3 run.py. The primitive update never multiplies operands. The controller constructs the two words separately, except in the explicitly marked repeated-addition control. For every period tested, both signs, every pair from −12 through 12 and two distinct starting points, it compares six word identities including central conjugation, opposite ordering and repeated addition. It also counts squares via common neighbors and checks all eight signed choices of horizontal frame. For the abstract automorphisms it checks images of generator edges at three starting vertices per unit. Across 13 finite periods through 30 the affine benchmark was checked by exhaustive enumeration of slopes and modal intercepts over the complete residue domain. The infinite domain uses the same finite word tests and the proof above. This experiment tests algebraic interfaces in a specified graph. It does not demonstrate physical access to those registers or self-generated arithmetic.
