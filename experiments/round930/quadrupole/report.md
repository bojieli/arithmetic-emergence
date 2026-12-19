# The scalar quadrupole is too small to explain the R24 discrepancy

Expand the incident scalar in Legendre degree two about the source. The coefficient multiplying r²P₂ obeys a seven-dimensional radial Laplacian. Project the returned field onto the receiver's spherical mean, and use the R911 linearized receiver. Apply the same physical mask to the source tangent as in R923.

The original centered expanded stencil fails under refinement. The peak returned scalar grows from 2.34×10⁻⁶ at h=2 to .606 at h=1 and diverges at h=.5 even with a halved time step. Discard the parent-directory results. The [replacement](stable/scatter.cpp) uses radial flux across faces weighted by r⁶ and the exact shell volume. At h=2,1,.5 the unmodified 480–720 contribution converges from −.27263 to −.27198 to −.27181 ppm. Over 600–720 it converges from −.17320 to −.17207 to −.17179.

At h=.5 the predicted changes upon masking at radii 24,48,80 are +.061,+.244,+.271 ppm over 480–720 and +.022,+.165,+.171 over 600–720. This contribution has the wrong sign and insufficient magnitude for R24's remaining discrepancy. At R48 the even-part prediction becomes −.906 and −2.056 ppm when adding these changes to R927. This is a secondary check for R910. Scores (`stable/latest.log`). Reproduce from stable with sh launch.sh followed by score.py using R408 Python.
