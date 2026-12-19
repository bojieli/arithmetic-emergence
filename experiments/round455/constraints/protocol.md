# R455 — Can a local graph update carry helicity two?

Start with a fixed three-dimensional cubic array, one connected parity component of the graph with face-diagonal bonds. At each bond put a signed perturbation of a positive common weight. Keep the arithmetic cell as a spectator for dispersion, and let a scalar probe see changes of the spatial Laplacian. Insert no metric variable or coordinate gauge. Test as separate inputs the conservation at each node of (i) total bond weight and (ii) vector force balance with opposite endpoints carrying opposite forces along the bond. Define reversible moves with compact support by alternating minors of their incidence matrix, a sufficient construction with no inverse derivatives. Couple each move to a momentum by harmonic equations preserving the sum of squares. Test all four subsets of (i),(ii).

Predictions at generic long wavelengths with both constraints present:

* Two finite-frequency weight modes remain. Reconstruct the quadratic form sensed by a long-wave scalar probe and project onto transverse traceless tensors. Test convergence against the two shear polarizations of a displacement wave. Check angular phase using rotations about the wave vector by π/5. Require overlap with the TT plane >.9999 by |k|=.03. Distinguish the continuum embedding from true continuous rotations at finite spacing.
* For equal local kinetic coefficients and both constraints, the simplest minor moves carry three spatial derivatives. Expect ω proportional to |k|³ rather than |k|. Tabulate convergence and anisotropy on random directions. Test whether other analytic local moves can recover a linear dispersion by solving the homogeneous transverse polynomial equations in the long-wave limit through degree 3.
* Vary individual move amplitudes and edge stiffness. Distinguish exact degeneracy, propagation exponent and mode count. Allow a weak direct independent update on every edge as a symmetry-breaking control. Test a cubic-symmetric stiffness splitting. Scan for singular constraint ranks away from k=0.
* Check coupling of a resting scalar to the weight perturbation versus a propagating scalar. Compute static susceptibility from the reversible equations. Distinguish wave polarization from gravity.

Use deterministic directions and rank tolerance 1e-10 relative (sensitivity 1e-8 and 1e-12). No GPU. Conditional on spatial dimension, bond orientations, linear weak perturbations, graph rules and probe coupling. 

## After observing cubic dispersion

Try a second route to linear propagation. Use unconstrained scalar wave dynamics on each bond, restrict both initial positions and velocities to the balanced plane and check propagation by commuting with the scalar spatial Laplacian. Test the response to a directional source. Compare its unprojected compatibility, nonlocal orthogonal projection, one local minor factor, and two reciprocal minor factors. A single compact source factor costs k³, and the reciprocal static exchange should scale as k⁴. Also check the pure trace mode source. Verify the small-degree polynomial obstruction in integer arithmetic independent of SVD.
