# Direction-dependent travel times from the cell calculation

Both primary layouts meet the [forecast](protocol.md). Seven angles and three radii were tested, with a common transverse speed of .71276819. At h=.04, dr=1, the XY material has a 10% threshold speed of .74038 axially, .72995 at |cos θ|=.8, .72219 at .6 and .71264 transversely. Its slowness RMS error against the predicted ellipsoid is .0472%, compared with 2.458% for a sphere. The largest error is .0807%. The corresponding maximum discrepancy in relative plateau heights is .115%.

The rotor case has .161% slowness RMS error against the predicted ellipsoid and .399% against a sphere. The largest error is .313%. Opposite axial directions give .71891 and .71460. The asymmetric transient shifts when changing the threshold. A one-way threshold difference cannot establish a difference in the fundamental speeds in opposite directions. The largest discrepancy in relative heights is .325%. The radial step 2 comparison leaves the conclusions unchanged. Numerical outputs (`progress.log`) include the R772 controls. The h=.02 comparisons are complete. At dr=1 the 10% threshold maximum slowness errors are .0800% for XY and .0322% for rotor.

The effective anisotropy survives the nonlinear generation of the scalar wave. The chosen transverse coefficient gives a fixed reference. This experiment does not derive isotropy or identify threshold speeds with the maximum signal velocity.

Interactive comparison (`directions.html`) of the primary data and controls. Select the arrival threshold and radial step, or focus on the balanced media. The plot uses three radii per direction. All 12 control combinations were exercised by [test.js](test.js) in a simulated document.
