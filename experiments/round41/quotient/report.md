# Is the multiplication rule necessary for three-dimensional propagation?

**No within this experiment.** A connected control has the same 4,500 sites and six edges per site, but every XY rectangle acts trivially. Its full diameter is 34 steps compared with 14 in the arithmetic model. All fields prepared identically on the five residues of each visible site evolve identically on these two graphs. Their accessible geometry at large scales depends on how many base directions remain extended. The arithmetic rule affects the distance to a specific residue and the dynamics of nonuniform preparations.

## A connected intervention

Use x and y modulo ten, w modulo nine and z modulo five. X increments x and W increments w. A Y move increments y and adds $g(x,y)$ to z. Its inverse subtracts the shift on the reversed edge. Test three laws with the same positive neighbor coefficients.

* The area law has $g=x$. A rectangle starting at the origin with sides a,b adds ab modulo five.
* The carry law has $g=1$ when y = 9 and zero elsewhere. Replacing y,z by the single index $y+10z$ turns Y into an ordinary cyclic shift of length 50. X and Y commute, so every rectangle adds zero. This eliminates the rectangle multiplication readout while keeping all 4,500 sites connected.
* The quadratic law has $g=x^2$. It preserves the individual X, Y and W periods of the area example. Its rectangle at the origin adds $a^2b$ modulo five. At general x it adds $(2ax+a^2)b$.

Testing all 25 operand pairs from zero through four gave respectively 25, 9 and 13 matches to ab modulo five. The nine in the carry control are exactly the zero products. The quadratic law leaves the histogram of rectangle residues unchanged while changing which pairs produced them. Thus even the full histogram from this protocol cannot validate the multiplication table.

## Equality of every uniform experiment

Use the same real two-frame law as round38/joint with spacing one and time step 0.2,
$$
u_{t+1}=1.72u_t-u_{t-1}+0.04\sum_{j\sim i}u_t(j)+0.004u_t\log u_t^2.
$$
The local logarithmic product vanishes at zero. Suppose both initial frames are independent of z at each fixed x,y,w. Every neighbor map permutes the five hidden entries, so a uniform value passes through unchanged. Every local force also gives the same value on identical inputs. Induction leaves **exactly** the same equation on the 900-point base with no z coordinate. This proof allows any permutations on inverse edge pairs and any common local force.

The result persists for arbitrary sequences of uniform interventions chosen from earlier visible measurements. When the noise model is the same, the complete transcripts of any such adaptive experiment have identical probability laws. With equal prior probabilities for area and carry, the optimal choice from these records succeeds half the time. This argument only covers measurements that depend on the field values and base labels. An observer who can track individual tags around loops has additional information. The conclusion concerns the particular commutator realization of multiplication, not all arithmetic in the field equation.

We ran all three lifted graphs and the base separately, with a positive pulse on every origin residue and with two randomly populated residue-uniform frames, at scales 0.1, 1 and 3. Through tick 32 the lifted graphs gave identical mean fields at every base vertex. The direct base values agreed within $10^{-12}$. The runs check the implementation. The induction is independent of precision, amplitude and run length.

## Why averaging the detector alone is different

For a pulse of amplitude A aimed at the origin's single residue z = 0, the two shortest paths to (1,1,0) meet at tick two. Each contributes $s=0.04^2 A$. In the carry graph both reach the same residue. In the area graph they reach different residues. At tick three all linear contributions to the mean still agree. The mean in the carry graph exceeds that in the area graph by
$$
\frac{0.004}{5}\left[2s\log\big((2s)^2\big)-2s\log(s^2)\right]
=\frac{0.016\,s\log 2}{5}.
$$
Here the logarithms act on squared amplitudes. At A = 1 the measured difference was 0.00000354891. By tick 32 the largest difference anywhere across the history had reached 0.01143. For the quadratic versus area laws the corresponding maximum was 0.003075. Dropping the logarithmic term leaves the mean equation closed for every preparation. The numerical linear control agrees to within $10^{-12}$.

## Projected distances and growth

Every path on the full graph projects to a base path of the same length. Conversely, a base path lifts from any chosen initial residue, ending somewhere in the target fiber. Thus the base distance equals the minimum lifted distance over target residues. For a positive unit pulse the earliest possible field at distance j is $0.04^j$ times the number of shortest paths. Every on-site term sees zero until this first arrival. Consequently first nonzero arrivals of the **mean** give precisely the base distances even for the single-residue launch. The code verified this for each of the 900 endpoints. A finite detection threshold can miss these extremely small first signals.

For an origin at residue zero, the number of lifted targets attained at their base distance was 3,492 of 4,500 for area, 990 for carry and 3,348 for quadratic. The greatest extra distance was 6, 20 and 6 steps respectively. The quotient has 900 sites and diameter 14. The area and carry controls have diameters 14 and 34 by translation symmetry. The quadratic control's greatest measured distance from the selected origin is 14. On this small system all ball volumes eventually saturate. In particular the quotient has 129 sites at radius four or less and 619 at radius eight or less.

To examine larger systems use area graphs on square sides 655,360. Compare the quotient, five residues and 655,360 residues. For each use W of length nine or 655,360. These are exact volume calculations without allocating the larger graphs. When the center is finite, every residue can be reached by a fixed-length adjustment at large radius. The unwrapped XY base then contributes two powers of radius. When the center is still unsaturated the extra range of signed area contributes two more powers. A long W axis adds one power in either case.

From radius 128 to 256 the doubling exponents with long W were 2.99149 for the quotient, 2.99213 for five residues and 5.00262 for the large residue cycle. With W compact at nine they were 2.01947, 2.01969 and 4.05237. The uniform sector therefore hides a change of two powers in the full state count over the tested scales. Changing W also changes visible geometry. It is not an indistinguishable intervention if the observer can explore sufficiently far along W.

For reproducibility, the XY count uses nonnegative endpoints x,y after reflection. Let $n=x+y$, $s=n+\lfloor(r-n)/2\rfloor$ and $M=\max_{x\le i\le s-y}i(s-i)$ over integers. The maximum signed area is M by bounding horizontal span given the number i of positive X moves and s−i of positive Y moves. Order negative Y, positive X, positive Y and negative X to attain this. Word reversal gives minimum xy−M, and adjacent swaps fill the intervening integers. Count $\min(p,2M-xy+1)$ at each endpoint, including reflected multiplicities. Summing over W shifts with the remaining radius gives the exact product ball. The large X and Y periods cannot wrap within this radius.

Run python3 run.py to regenerate results.json. The small-graph distances use direct breadth-first enumeration. A second run reproduced all outputs byte for byte.
