# A finite-step decomposition of phase

This calculation uses the [R369 motion rule](../motion/methods.md) and additional samples of the force stencil on the centerline. It is an accounting identity plus a check of numerical integration. It is not a forecast model.

## Separating motion from local evolution

Let $z_j(w)=mQ_{1,j}(w)+iP_{1,j}(w)$, interpolated linearly in W, and let $w_j$ be the independently measured action centroid. Write $Z_j=z_j(w_j)$. A change over one step has a fixed-position part and a translation part. Average the fixed-position increments at the two endpoints,

$$
\Delta Z_{\mathrm{fixed}}=\tfrac12
\left[z_{j+1}(w_j)-z_j(w_j)+z_{j+1}(w_{j+1})-z_j(w_{j+1})\right].
$$

The translation part is $\Delta Z-\Delta Z_{\mathrm{fixed}}$. This splits cross terms symmetrically. It uses interpolation at both positions even when the centroid crosses an integer site. No continuum assumption on spatial derivatives enters the split. Other conventions can divide mixed increments differently.

For nonzero adjacent values on the continuous log branch, define

$$
M=\frac{\log(Z_{j+1}/Z_j)}{Z_{j+1}-Z_j}.
$$

When the increment vanishes take the limit $1/Z_j$. Each complex increment X contributes $-\operatorname{Im}(M X)$ to the measured phase advance. The contributions sum exactly to the negative argument of the adjacent ratio. A least squares slope of their cumulative sums is linear in those phase advances. Hence the same decomposition applies to the late phase rate. This is an allocation along the measured increment, not a decomposition into separately observed clock frequencies.

## Reconstructing the local force

Write F for the positive restoring force in $\dot P=-F$ in the bulk. Let $G(V)$ be the row derivative with the coefficient held fixed and $B$ the local sum of squared differences in the row energy. The force is

$$
F=F_0+(C-1)F_0+C[G(V)-G(1)]+C V(1-\tanh^2(4\tanh q))(1-\tanh^2 q)B,\qquad
F_0=L_0 q+G(1).
$$

The four components correspond to linear force, the common coefficient C, changed row weights V, and the derivative of those weights. We independently reconstruct the force on the CPU from the archived neighbor values. The free comparison uses only the first term.

At the centerline the sponge is inactive. With a centered momentum and step δ, the expected momentum increment is $-\delta(F_j+F_{j+1})/2$, while the canonical coordinate advances by $\delta(P_j-\delta F_j/2)$ up to integration and roundoff error. Thus before spatial interpolation the complex contribution of a particular force term f is

$$
-\delta\left[m\frac{\delta}{2}f_{1,j}+\frac{i}{2}(f_{1,j}+f_{1,j+1})\right].
$$

The subscript 1 is the first internal harmonic. Add the kinematic increment $m\delta P_{1,j}$. Apply the same two-position averaging rule as above, and keep the residual needed for exact closure. Comparing fitted rates requires division by one common rest rate after subtracting the corresponding stationary contribution.

## Removing components in the readout

Re-evaluate F after removing either the label mean, the second harmonic and conjugate, or both from the real q stencil. Recompute the nonlinear coefficients. Keep momentum, path, interpolation and M at the measured values. These substitutions isolate sensitivity of the force contraction to the removed components. The resulting frequency contributions are not those of a trajectory evolved with a field component suppressed, and they need not sum because the force is nonlinear.
