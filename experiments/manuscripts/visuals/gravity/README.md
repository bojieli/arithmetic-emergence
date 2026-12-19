# Sources and rendering

Run python3 manuscripts/visuals/gravity/draw.py from the repository root with NumPy, rsvg-convert, FFmpeg and Avenir Next and Georgia installed. The project interpreter round408/clocks/.venv/bin/python works in this checkout. The --quick option regenerates the PNGs and the two CSVs without encoding GIFs. Both looping GIFs are 1040 by 720 pixels, 12 frames per second for eight seconds and a 15-frame end hold. Their same-name PNGs show the final frame.

## Gravity

[Motion experiment](../../../round769/distances/report.md) · Recorded pair at D=200 (`../../../round769/distances/tour_pair200_.04_760_2.txt`) · [Estimator](../../../round769/distances/score.py) · Seven-run numerical results (`../../../round769/distances/results.log`)

Each dot in the top diagram marks a measured axial field centroid in a layered, axisymmetric medium. Outlined circles show initial centers. The dot radii have no physical meaning. At initial separation D=200, the separation at time 760 is 195.8592. The displayed centroid displacements are multiplied by 30 relative to the initial separation. The labels and plot use the unscaled numbers. The animation advances by eight simulation units per frame, and includes every archived integer sample in the plot. This is a measurement of relative motion of prepared cores in an axisymmetric model.

The right panel summarizes seven complete runs separately. The archived spacing is .04 axially and 2 radially, with aperture 36. For each initial distance D=200,220,…,320, fit the left displacement minus right displacement over 560–760 on constant, centered time, half squared centered time and sine and cosine at twice the isolated frequency. The quadratic coefficient is relative closing acceleration. A log–log regression gives exponent 2.01582613. The rust prediction uses 2c³Q/D² with c=.712768189823743, Q=.8879636367810232 from R769 without fitting its normalization to these distances. The CSVs retain the time series and fitted accelerations. No error bars or claims of exact universality follow from this short distance range.

## Light

[Neutral propagation analysis](../../../round777/null/report.md) · [Conformal model](../../../round404/geometry/report.md)

The teal ray represents the neutral aligned signal of the smooth canonical model. It has exactly zero deflection in an aligned vacuum exterior. This is the model’s light analogue. The diagram supplies a general-relativistic weak point lens as an analytic comparison. It does not depict a simulation of electromagnetic or tensor fields. For horizontal coordinate x relative to M and downward displacement y from the incoming asymptote, the first-order ray obeys y″=2GM b/[c²(x²+b²)^(3/2)]. Integrating with asymptotically zero displacement and slope gives y=(2GM/bc²)[√(x²+b²)+x]. The asymptotic change in slope is 4GM/(bc²). For legibility the drawing uses an exaggerated coefficient .14 multiplying the bracket, b=157 pixels. The two markers share horizontal position, with dashed continuation guides. Time delay is outside this comparison. Rings are fixed radial guides.

## Dimensions

[Geometric decomposition](../../../round404/geometry/report.md) · [Sextic control](../../../round514/dimension/report.md)

With common canonical kinetics, internal magnitude ρ and potential degree p, the requirement that both angular terms use a single conformal metric imposes Ω^(D−2)=ρ² and Ω^D=ρ^p. For varying positive ρ the compatible degree is p=2D/(D−2) where D counts spacetime dimensions. The small spatial lattice drawings illustrate how many directions are used in the two constructions. Grid extent is illustrative. The model does not dynamically choose the number of extended directions.
