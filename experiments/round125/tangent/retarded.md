# Secondary prediction at finite travel time

This comparison was added after inspecting R122 cubic and the first CPU static predictions, before acquiring any R125 GPU data. At d = 56 and emission time t = 64 the expanding front lies only about one source width beyond the detector. An approximately static central phase can coexist with a substantially enhanced radial derivative. Test the same discrete charged tangent as protocol.md with the entire retarded radial profile substituted in place of the linear profile. This calculation uses no measured scalar potential.

Let h be the source width 7.5, β the R111 upper-band axial dispersion curvature, h(τ)² = h² + (βτ/h)², c²=.04(25+K). Define F(y,τ)=exp[−y²/h(τ)²]/h(τ). At position displacement (x,y,W) from a probe launched at radius d, write r²=x²+y²+(d+W)². The dimensionless profile normalized to the original δ is

B(r,t) = (c d)/(√π r) ∫₀ᵗ [F(r−c(t−τ),τ)−F(r+c(t−τ),τ)] dτ.

This is the spherical retarded Green function in R111 evaluated at t=64+.2n. Use all twelve oriented neighbor differences in the R125 tangent force, retaining the y phases. Apply the same periodic factor eₙ. The neutral filtering at order two spatial derivatives is neglected. The matter approximation ignores taper and anisotropic dispersion of the source and models its scalar emission rate by the original J₀. The probe uses the original taper and the exact linearized space and time update. Check the broadest far prediction against twice the radial and temporal quadrature resolutions.

Expect at least 25% greater absolute slope response at d56, width 8.5 than the static tangent. Expect <10% relative phase error and <15% relative RMS slope and intensity-centroid errors over the four held-out points. Compare each to the frozen static estimate. A success here would explain apparent dependence on radius through the propagation time. It would leave the failures of the static estimate unchanged.
