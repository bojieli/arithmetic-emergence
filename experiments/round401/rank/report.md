# Why adjusting one scalar coupling cannot recover the static response

At fixed spacelike transfer along w, conservation gives T with zero w row and column. From the trace reversal in [Carroll, chapter 6](https://arxiv.org/abs/gr-qc/9712019), the static exchange in four spacetime dimensions, divided by the common inverse squared wave number and calibrated to unit rest response, is

    K(T,U) = 2 Tᵃᵇ Uₐᵦ − tr(T) tr(U).

For null streams T=u⊗u, u=(1,cos θ,sin θ,0), this gives 3−4 cos Δ+cos 2Δ. With n≥5 uniform angles, Fourier orthogonality yields eigenvalues 3n, −2n twice and n/2 twice. Including rest replaces the constant eigenvalue by a block [[3n,2√n],[2√n,1]] of determinant −n. Hence ranks five and six. For a single simple scalar pole with regular vertices the residue is a(T)b(U), of rank at most one. Even opposite directions alone give [[0,8],[8,0]], rank two. The optimal rank-one relative Frobenius error for uniform beams is √(1−9/17.5) ≈ 69.69%. This is an error across a matrix of responses, unrelated to the boost residual.

test.py also checks finite transfer using the stress interference between two on-shell modes with opposite w momentum. results.txt records n, transfer, rest flag, rank, optimal rank-one error, distance to the positive semidefinite cone and positive and negative eigenvalue counts. All 24 checks recovered the predicted ranks, including perturbed angles at nonzero transfer. The eigenvalue signs do not measure radiated energy. Constraints can contribute to static exchange. The rank does not count propagating polarizations.
