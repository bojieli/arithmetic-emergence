# Can the article's counting argument predict drift at new phases?

R1276 calibrated each phase separately. Section 3 of the public article motivates a test based on the number of copies of the high harmonic in each contribution. For k=K−r with r=2,3,4, the direct route takes two high harmonics and 2r+1 fundamentals. The two folded routes use four high harmonics, or two opposite high harmonics and 2(r+1) fundamentals. After charge normalization the predicted signed trace is

    F a²b⁴ + G a^(2r+2)b² + (C cos(2θ) + S sin(2θ)) a^(2r+1)b².

The phase factors follow from counting signed high harmonics. Opposite pairs lose their initial phase. Two copies with identical sign acquire twice the phase. Here θ is an added rotation relative to seed 1, a is relative to A/256 and b to 10⁻⁶ in weighted amplitude.

For each of four sizes (101,151,201,301), three gaps and two steps (.0125,.00625), calibrate once per time sample using a=1 and 1/8 at b=1, with four phases 0,π/4,π/2,3π/4 at each amplitude. Use their means for F and G. Use the pair differences at a=1 for C and S. Test four new (a,b) pairs (1,.625),(.5,1.25),(.25,.625),(.125,1.25) at angles π/16,5π/16,9π/16,13π/16. No target phase appears in calibration. Compare maximum absolute error over time divided by each target's peak, requiring less than 5% in every case. Report failures. Compare with keeping the prediction fixed at θ=0 and with omitting G. This predicts across phases within a single radial model. It cannot predict coefficients on a new mesh or cycle.
