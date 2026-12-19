R448. In d=3 rev test whether the high-J transverse instability shuts by a static crossing, as suggested by R412, or a finite-frequency Krein collision. Continue from J=53.8. Find zeros of the lowest j_y=1 even T rotating stiffness near ω=.30 and .367. Count negatives via block inertia, inspect soft-mode gyroscopic eigenpairs and normalized energy sign q*Kq+v*v for imaginary eigenvalues. Check j=2, T-odd, w=1 and spatial ell=1 stiffness. A positive definite stiffness implies positive energy and no growing modes in that block. Compare R=90 against R=150, h=.5 against .25 and .125, report shifts rather than assume convergence. Preserve original homogeneous y=w=0 stability scope separately. No GPU. 

Follow-up after finding negative j=0,k_w=1 even stiffness at .34. Test dynamics, identify crossing points and measure h and R dependence. Include k_w=2 at .34 and .32. 

Nonlinear cross-check in y-independent, w-resolved rev sector, retaining all 25 x,z fields per w. Seed w first cosine, generic small radial perturbation. Fit log L2 norms t=60–140, require growth within 5% of .047702 at h=.5, ω=.34. Compare .30 control, amplitude and dt halving. Use massless outer Robin for w-uniform and charged Dirichlet, no lifetime inference.

Audit coarse-grid block inertias across ω=.395 to .27 in .0025 steps. Count every transverse j,k,T combination at ell=0 and ell=1, using conjugation and monotonic k. Test whether other sampled blocks add windows.

Near any simple real stiffness zero with vanishing projected Coriolis term, eliminate hard modes. Test λ² ≈ −e/[1+(Cq)*K_perp^−1(Cq)] using unit soft vector q of eigenvalue e against direct generator eigenvalues, on each side at Δω=±.0002, ±.00002. Require decreasing relative error.
