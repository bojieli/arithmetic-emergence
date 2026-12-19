# Why averaging is the relevant projection

In one spatial cell write u=(u₀,u₁,u₂,u₃,u₄). Let P replace every entry by the arithmetic mean. We use the Euclidean inner product on this five-dimensional real vector space. The uniform vector and every zero-sum vector are orthogonal. Consequently P is the orthogonal projection onto the uniform subspace, and I−P projects onto the four-dimensional zero-sum subspace.

## Exact graph operation

On the R52 graph, X increments x and Y increments y and z by 1 and x respectively. Starting at (x,y,z), take k signed X steps, then Y, then the reverse X steps, then the inverse Y step. The final counter is z+(x+k)−x=z+k modulo five. Periodic wrapping is harmless because both spatial periods are multiples of five. The vertical W coordinate is unchanged.

Let C be the cyclic shift of z by one. Averaging over the five endpoints for k=0,1,−1,2,−2 realizes

    P = (I+C+C⁻¹+C²+C⁻²)/5.

For k=0 one can stay in place. Each other path uses at most six short edges. On the character exp(2πirz/5), the eigenvalue of P is the sum of all five powers of the associated fifth root of unity divided by five. It equals one for r=0 and zero otherwise. This projection is the unique transformation with uniform output and unchanged cell mean. No arithmetic label needs to be known.

The graph supplies the required walks. Selecting those walks, collecting the values synchronously and replacing the state are additional operations. The scalar equation does not automatically perform them. The projection itself could also be applied to any accessible five-channel system. The signed rectangles explain how the group structure provides the channels here.

## Action of the tapered mask

For weight h at this cell, one update has the form

    u′ = (1−h)u+hPu = Pu+(1−h)(I−P)u.

It preserves the mean and multiplies every nontrivial counter harmonic by 1−h. Squared nonneutral norm is multiplied by (1−h)². Both stored slices obey this separately. A full reset h=1 loses the nonneutral component locally, while residual waves outside the mask can later enter the region.

Among updated fields with prescribed nonneutral part (1−h)(I−P)u, this choice uniquely minimizes the squared change to u. For an externally supplied uniform reference w as in R62, Pythagoras gives

    ||h(w−u)||² = h² ||(I−P)u||² + h² ||w−Pu||².

The first term is the R63 adjustment and the second is the extra neutral adjustment made in R62. The identity adds across both stored slices, all sites and phase histories with the same prescribed mask. It concerns field changes. It imposes no monotonic ordering of the net energy jump or of the absolute local-energy changes. Such energy diagnostics include derivatives, bonds and a nonlinear potential.
