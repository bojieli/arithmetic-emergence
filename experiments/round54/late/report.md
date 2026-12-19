# Can an interaction compute a product chosen after launch?

Yes in a controlled spatial experiment. This tests computation in a wave interaction. It uses a separate preparation from the long-lived moving clock.

At time zero the only nonzero amplitude is one at (o+a,0,0,s), with a zero preceding frame. Here o is a common spatial origin and s a counter offset. The first update has no dependence on b. At tick one add a unit impulse at each site in a short line from x=o−2 to x=o+2 at y=b, w=3−|b| and counter k. For b=0 use w=1. The transmitter specifies this line without knowing a. A second experiment uses a=0 as reference. Repeat each with k=0 through 4. At tick three for nonzero b and tick two otherwise, sum the joint wave minus each solo wave over all sites. Only these sums indexed by k reach the decoder. Return the index of the largest response minus the reference index modulo five. A tie to within 10⁻¹² is an abstention.

## Why this works

For b nonzero the unshifted distance between the point and the closest point on the line is three. Each nonzero coordinate difference has magnitude one or two, so a five-site jump cannot shorten the path. When the two waves can first overlap, they have traveled a total of three steps. Every shortest path must remain in column x=o+a. At a meeting site with ordinate y, the first wave has counter s+(o+a)y. The second has k+(o+a)(y−b). Equality requires k=s+(o+a)b modulo five. The same calculation gives k=s for the reference origin when b=0, and k=s+ob for a=0. Subtracting the indices removes both offsets.

The first arrivals are positive. The local nonlinear term F(t)=0.004 t ln(t²) has strictly positive excess F(u+v)−F(u)−F(v) for u,v positive. All linear terms cancel in the connected signal. At that tick it therefore suffices to sum the nonlinear excess over common arrivals. The code also checks the full update at o=s=0 for every signed pair and probe phase. The infinite lattice is represented by its finite reached sites.

## Results and limitations

Both original and revised rules recovered 625 of 625 cases, representing 25 signed operand pairs across 25 shifts. The weakest peak was 0.0001455 in the original and 0.00001236 in the revised rule. Flattening the graph throughout or only after the first tick gave 225 correct zero products and **zero of 400 nonzero products**. Turning off the short links or the local nonlinearity led to 625 abstentions each. The delayed control omits the probe during measurement and is an exact null by construction.

The spatial encoding and choice of probe are part of the apparatus. The matched reference, multiple trials, synchronized timing, access to the counter during preparation and global subtraction are resources. These deterministic symmetry-related cases give no estimate of performance under noise. The signed grid covers only residues modulo five. Run python3 run.py to replay.
