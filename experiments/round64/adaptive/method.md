# How the mask decides where to act

A moving wave carries five real counter values at each spatial position. At the scheduled intervention tick, write u for the present field and p for the previous slice. Let Fᵢ(u) be the ordinary acceleration from the graph neighbors and the local potential. We use the same centered velocity and energy diagnostic as R62,

    vᵢ = (uᵢ−pᵢ)/Δt + Δt Fᵢ(u)/2
    eᵢ = [vᵢ² + uᵢ² (1.1−0.1 log(max(uᵢ²,10⁻¹⁰⁰))) + ½ Σⱼ cᵢⱼ (uⱼ−uᵢ)²]/2.

The mean e across the five labels is computed before any state is changed. This diagnostic is local in space. Each eᵢ sees the ordinary six short bonds and six five-step bonds. The Y short bond also changes the counter by the X coordinate. Averaging across counter labels requires access to the five channels at each base position, or equivalent communication along the signed rectangles described in R63. No separate wave or instantaneous position input enters the main energy calculation or reset. The unchanged experiment still uses a separately tracked trajectory for writing, observing and measuring the footprint.

A launch amplitude proportional to exp(−0.05r²/1.01) gives a squared amplitude proportional to exp(−r²/10.1). The potential energy of a single resting unit-amplitude site is 0.55. We define an approximate distance by

    r_eff = √max(0, −10.1 log(max(e,10⁻¹⁰⁰)/0.55)).

Inverting the initial envelope supplies fixed energy thresholds. This proxy ignores velocity, bond energy and deformation of the initial shape. R is a setting for the thresholds. It supplies no geometrical radius constraint. The mask acts fully for r_eff at most R−1, leaves the state unchanged for r_eff at least R+1, and varies as a half cosine in between.

At R=5, projection is full above 0.112816 and absent below 0.0155734. At R=10, the corresponding cutoffs are 0.000180887 and 0.00000344690. At mask value h the operation on each time slice separately is u′ = u + h(Pu−u), with P the mean over counter labels. A local mean is preserved. The deviation from that mean is multiplied by 1−h. The exact check in the CUDA code compares these identities with the executed updates.

The spatial comparator shifts the same adaptive weights 125 microsteps along negative W. It accesses distant values and intentionally breaks locality. An independent diagnostic compares h and the squared adjustment outside a radius R+1 around the reference centroid to the corresponding totals. That diagnostic receives the center after the update. The intervention kernels never receive it.

## Time and state

This controller reads the current and previous slices already used by the second-order wave update. It requires no future information. It is activated externally once at tick 212 after the first source, at the instant the new pair of inputs begins. The model does not decide when an instruction has arrived. Without this scheduling the controller would also act on energetic sites before a new write. No claim is made about the effectiveness of a continuously active mask.

## Replication

Run sh replay.sh with the archived binary data and log files in this directory, plus the R61/twopass and R63/projection data. For GPU regeneration on the authorized cloudml host run sh replay.sh --gpu. The scripts use GPU 0. generate.py derives adaptive.cu from the R63 source. Each binary block has 58 ASCII values, followed by a 51 × 51 complex disk in little-endian double precision. The first 18 values follow R61. The five successive groups of eight give pre- and post-intervention energy, signed change, summed absolute site energy changes, total mask weight, squared adjustment on both slices, and the mask weight and squared adjustment outside the nominal R+1 sphere. Each group represents one synchronized scan phase.

The mask footprint fractions aggregate numerator and denominator over four old inputs and five phase settings. The trajectories for the two replacement choices share identical histories before the reset and are counted once for those quantities. The signed energy jump and summed absolute site-energy changes are numerical intervention diagnostics in lattice units. No physical controller efficiency is assumed.
