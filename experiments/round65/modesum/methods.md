# From a transverse mode to an axial evolution

## A separable neutral wave

Use the same periodic graph, force, time step and observer as in [the spatial forecast](../../round64/tangent/methods.md). For motion along W alone, a candidate neutral field has the form $b(x,y,w,t)=G_x(x)G_y(y)a(w,t)$. Choose the positive profiles of peak one so that
$$
(L_j G_j)/G_j+0.2\log G_j=c_j,\qquad j=x,y.
$$
Here $L_j$ sums neighbor differences with weights 0.25 at one step and 1 at five steps. A symmetric log-profile Newton iteration starts at the original Gaussian. It finds a stationary numerical solution on each periodic axis. No uniqueness or global stability claim follows. The two constants differ slightly because the periods differ.

In the absence of the logarithm floor,
$$
F(ga)=gF(a)+0.2ga\log g.
$$
The Laplacian of a product receives one term from each axis, and the neutral background has no twist across residue copies. The time difference acts only on $a$. The two transverse terms become constants by the stationary equations. Consequently the neutral packet follows the one-dimensional recurrence
$$
a_{i+1}=2a_i-a_{i-1}+\tau^2[L_w a_i+(c_x+c_y)a_i+F(a_i)].
$$
The same identity determines the axis-integrated energy. In each periodic direction the neighbor difference squared, summed over sites with the factor 1/2 for double counting, equals $-\langle G_j,L_jG_j\rangle$. This cancels the transverse logarithm in the potential. Apart from an overall normalization, the energy density along W is the axial kinetic term plus axial spring terms plus $a^2(1.1-c_x-c_y-0.1\log a^2)$. The moving center follows from its circular mean. The profile solves a discrete stationary equation, while the previous Gaussian approximated the continuum stationary equation. The numerical floor on very small fields breaks exact separability in tail regions. We test the effect by comparison with a separate three-dimensional calculation under the same new launch.

## The weak internal signal

Write the real variation across copies as $\Re[Z(x,y,w,t)\exp(4\pi ir/5)]$. The two nearest Y steps now contribute phase factors $\exp(\pm4\pi i x/5)$. Denote this twisted transverse Laplacian by $L_{xy}^{(2)}$. Its paired weights are complex conjugates. Define the time-independent Hermitian operator
$$
H=L_{xy}^{(2)}+0.2(\log G_x+\log G_y).
$$
For an eigenvector with eigenvalue $\lambda$, the axial coefficient $u$ obeys
$$
u_{i+1}=2u_i-u_{i-1}+\tau^2[L_wu_i+(\lambda-0.8+0.1\log a_i^2)u_i].
$$
Each transverse mode evolves independently between writes. This is a statement about the first variation around the specified separable neutral state. An arbitrary finite signal can change the background and excite other harmonics. The same regularization warning applies to the derivative near a zero.

## Computing the mode sum

The exact transverse operator has 75,000 complex coordinates. Diagonalizing that full matrix is unnecessary. Starting from the initial transverse perturbation profile, form an orthonormal sequence spanning the first $K$ powers of H applied to that profile. Lanczos projection gives a real symmetric tridiagonal matrix. Its eigenbasis would generate a sum of independent one-dimensional recurrences, one per retained eigenvalue. Evolving the tridiagonal coefficients computes exactly the same projected answer without explicitly diagonalizing the matrix.

The write is spherical. Its transverse mask depends on the axial coordinate. There is no reason a single transverse eigenmode would survive this operation. At each axial coordinate, reconstruct both prewrite slices on the masked sites, multiply by one half and project into a second basis of dimension $2K$. This second basis starts from the transverse readout vector. The known linear readout then uses its first coefficient. Conjugation combined with Y reflection leaves both starting vectors invariant and commutes with H. Thus the inner products are real and the two mirrored mask contributions can be combined. No new symmetry is imposed on the unknown written angle.

The program uses full reorthogonalization and compares four truncation orders. They span progressively more powers of H, not a list of lowest eigenfrequencies. At the primary order the postwrite state stores 192 complex amplitudes at each of 500 W positions, versus 187,500,000 real values per 3D time slice in the original implementation. Basis construction and the spherical projection require additional memory and work.
