# Weak-wave prediction of the clearance failure

The initial weak packet has a spatial Gaussian envelope with s=9.5. The quadratic expansion of the upper carrier gives transverse curvature −0.29205 and axial curvature −0.21367. The linear envelope propagator multiplies a Fourier component k by

    exp[−i(D⊥ |k⊥|² + D∥ k∥²) Δt/2].

The initial profile, free propagation and applied damping factor each separate into transverse and axial factors. We propagate a square of side 100 and an axial ring of length 200 independently in a frame moving with the group velocity. At every complete eight-tick cycle (Δt=1.6), multiply by the specified layer. Norm retention is the product of the two squared-norm ratios. The estimate ignores nonlinear mixing, higher dispersion, background oscillations within a cycle and changes of the carrier relation between consecutive time slices.

The [first sweep](protocol.md) was specified after seeing the original weak control. It predicts 73.30% of the initial action retained with the original wide layer, compared with 73.67% in round 96. The margin on the 30% criterion is large. The periodic calculation retains all its norm to printed precision. The largest change in final retained fraction on doubling the grid among the four checked masks is below 0.000005. The prediction for the closer strong layer of round 98 is 62.04% retained, 39.35% in the core and peak 31.13% of launch.

At transverse 20–48 and axial 39–90, changing the coefficient from .002 to .10 decreases final retained action from 73.02% to 42.68%. Increasing it to 2 raises retention to 49.58%. Stronger pointwise attenuation can also alter wave propagation near the layer. This nonmonotonic result alone cannot quantify reflection.

The [duration test](duration.md) doubles the observation to T=2892.8 and centers the axial layer on the predicted packet. All three tested strengths meet the final weak clearance thresholds in this approximation. The predefined lowest-core criterion picks .02. Its predicted total retention at T=1446.4 is 48.43%, falling to 20.29% by T=2892.8. At the final observation it predicts 5.26% of launch action in the core, with 9.70% of the initial peak amplitude. Round 99 tests those estimates on the microscopic model. These calculations motivate a new control and leave the original failed calibration intact.

Run sh replay.sh with a C++17 compiler and Python 3. Results include both grids, all strengths and the longer follow-up. The analysis reads the archived weak run in round 96.
