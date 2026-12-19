# Mutual acceleration after launch with no initial neutral field

This is a direct two-body experiment in the same canonical microscopic rule as the moving clocks. Each R16 packet is a prepared charged wave, displaced 64, 80 or 96 sites to either side of the origin. No force between centers is computed by the solver. The chosen primitive interaction allows a scalar source and reciprocal response, so the experiment tests whether that mechanism survives finite wave size, radiation and internal motion. It cannot establish why the interaction exists. See protocol.md.

## Observables and controls

Calculate a positive carrier action proxy in the right ball and its first moment about the original center. For the reference add the single-packet density to its spatial reflection before taking their centroid. Subtract that centroid from the pair centroid. Average the shifts from opposite initial signs of the partner wave. This procedure cancels much of the linear interference. Ratios are nonlinear, so perfect cancellation is not expected. Use a least-squares quadratic in time 48 to 128 after the nominal center-to-center wave travel time. Acceleration is twice the quadratic coefficient. These are deterministic runs with three distances over a factor of 1.5. A fitted exponent to many digits is not a precision measurement of a universal law.

For D=128,160,192, the primary inward accelerations were 0.00013854, 0.00009059 and 0.00006154. The products with D² were 2.270, 2.319 and 2.269. A log-log fit gives an exponent of 1.998. The signed angular density gives 1.999. In a smaller ball the two exponents become 1.811 and 1.819. Final 3R retention exceeded 96% in the main runs. Until D−64 the sign-averaged centroid differences were below 8×10⁻⁷ sites. This is a timing check, not a proof of strict causality.

At D=160 the free-control signed accelerations were +2.55×10⁻⁵ and −2.44×10⁻⁵. After sign averaging the residual was +5.72×10⁻⁷, about 1/158 of the interacting signal. Free packets were highly dispersed. Retention in the ball was only 26%. The two interacting accelerations were both inward and differed by about .22% of their mean.

The initial scoring script mistakenly read an aperture sum as total energy since the measurement slots were reassigned. We removed that output. The independent repeat in ../pairbudget explicitly saves energy and momentum in separate slots. At D=160 the isolated energy was 29.284 and maximum relative energy drift .000165 or less. The right-ball momentum slope divided by initial isolated energy gave a mean inward acceleration .00008245. This agrees on sign and differs by 9% in magnitude. Momentum is a local centered derivative diagnostic. It need not be conserved exactly by lattice translations.

## The arrival impulse

This calculation followed inspection of the primary data. In a weak point-source approximation the initially absent scalar potential builds up as −C Θ(t−D)/D, where C≈E/(4π). Its derivative contains an impulse C δ(t−D)/D in addition to a continuing C/D² inward acceleration. With h=max(0,t−D), holding separation fixed in the force, the estimated shift per packet is

    x ≈ C [h/D + h²/(2D²)].

This uses energy from a separate isolated run without fitting pair positions. It approximates a suddenly created static source by a sharp front. Extended packets smooth this front. At D=160 the final shift was 2.480 sites versus 2.610 with the front and .746 omitting it. Late RMS errors for D=128,160,192 fell from 1.55,1.24,1.03 sites to .108,.088,.072. Displacement alone therefore overstates the evidence for a sustained force. We score the late curvature separately. See ../holdout for a prospective test.

Replay with bash check.sh. Columns in scores.txt are setting, channel (5 and 7 give 3R action and angular density, 1 and 3 give 2R), mean signed acceleration, two sign-specific accelerations, final signed shift, maximum absolute early shift, minimum final retention across the two signs and minus acceleration times D². Run bash front.sh to regenerate front.txt and the article illustration.

## Numerical controls at D=160

The primary inward acceleration changed from 9.0588183×10⁻⁵ to 9.0588237×10⁻⁵ when the periodic side increased from 540 to 660. Halving the time step on side 540 gave 9.0352449×10⁻⁵, a .26% change. All primary signed means met the declared controls. The larger side at this separation does not test image effects at D=192.
