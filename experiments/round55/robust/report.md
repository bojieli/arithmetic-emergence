# Can a background erase the product?

Yes. At a first meeting, let u denote the undisturbed field and x,y the two positive arriving increments. The connected response is

$$M(u;x,y)=F(u+x+y)-F(u+x)-F(u+y)+F(u),\qquad F(t)=0.004t\ln(t^2).$$

Every odd F gives zero at u=−(x+y)/2, regardless of the magnitudes. This invalidates an inference from the correct geometric phase to a detectable interaction on an arbitrary background.

## One background, all inputs

Use the revised wave rule at H=1, period five, positive unit launches. The point is at column o+a. At tick one the second input reaches a line at transverse position (b,3−|b|). At tick two the waves can meet in that column only. In the ordinary three-step paths, the first arrival has amplitude 0.0001 or 0.0002 according to the number of orders of two unit steps, and the second has amplitude 0.01. For b=0 the displacement three along W also has paths with steps 5,−1,−1. The two extra meetings at W=4 and −2 have increments (0.0008,0.01) and (0.0001,0.04).

This last detail corrected our protocol. The original cancellation attempt predicted constant second amplitude. Direct evolution found residual 2.28×10⁻⁵ at W=4 for b=0. We added both sites and kept the result exploratory. The other inputs are unaffected.

Assign the cancellation value at each possible meeting position for every counter and all x from −2 to 6. This assignment depends on neither operand. The background can be prepared with finite support. Given the desired background at tick two, set tick one to zero, tick zero to the negative of tick two, and obtain tick minus one by reversing the update. The calculation tested all 625 inputs and offsets by arrival enumeration, plus four direct full-field checks. The largest positive-probe residual was below 6×10⁻²⁰ in the formula and 1.5×10⁻¹⁶ in direct evolution.

## A detector with a guaranteed margin

Repeat the measurement with both signs of y. Sum the connected signal over counters at each visible site and keep the largest absolute reading across sites and signs. At every first meeting only one counter can contribute. Let 0<x<y and |u|≤B. Choose the plus sign if u+x/2≥0 and the minus sign otherwise. For the plus case, for every t between u and u+x we have t≥−x/2, so |t+y|−|t|≥y−x. The minus case follows by reflection. Integrating the difference of the derivatives F′ along the interval gives

$$\max_{s=\pm1}|M(u;x,sy)|\ge0.008x\ln\left(1+\frac{y-x}{B+x}\right).$$

The logarithmic singularity is integrable. The implemented floor at squared amplitude 10⁻¹⁰⁰ changes F by at most 0.008×10⁻⁵⁰/e per evaluation, negligible at the displayed precision. The apparatus measures both signs, so it need not know u. The geometric mismatch channels are exactly zero. Taking B=2, x≥0.0001, x≤0.0008 and y≥0.01 gives a conservative margin above 3.67×10⁻⁹. An absolute error below half that margin **in each final connected reading** preserves the winning channel.

All 625 cases passed on each of four backgrounds, including the cancellation example, constant ±2 and a seeded random field at the meeting time. The flat control missed every nonzero product. These checks use repeated counter settings, synchronized trials, a matched origin reference, baseline subtraction and local sensors. They say nothing about storage after contact. Run python3 run.py.

## Why spatial resolution is essential for this guarantee

A second background can erase **both signs** after spatial summation when b is nonzero. Two sites contribute. In units of 0.01 for amplitude, their first increments are 0.01 and 0.02 and their second increment is s=±1. With f(t)=t ln|t|, write

$$g(t,a,s)=f(t+a+s)-f(t+a)-f(t+s)+f(t).$$

Constant factors and added linear terms do not affect a zero. Find u,v such that G(u,v) has both components g(u,0.01,s)+g(v,0.02,s) equal to zero. These values can be assigned at all possible first meetings by the number of arrival paths. No input labels are needed.

Newton iteration in cancel.py gives the center c=(0.87306967156727, −0.60389365199177) after rounding. In the original field units these amplitudes are about 0.00873 and −0.00604. With the numerical values, the pooled signal is below 2×10⁻¹⁹ across the b≠0 arrival tests. The independent direct evolutions in run.py give below 4×10⁻¹⁶ on the tested subset. The local decoder still recovered 625 of 625 products including the zero cases.

**Existence certificate.** In the maximum norm the residual at c is less than 10⁻¹⁴ and the inverse Jacobian at c has norm less than 14. The script certify.py checks these inequalities by rational arithmetic using the odd power series for the logarithm and a geometric remainder. In the closed square of radius 10⁻⁶ about c every argument of f has magnitude above 0.1. Thus each pure second derivative of G has magnitude below 40, with zero mixed derivatives. The map z → z − DG(c)⁻¹G(z) is a contraction with constant at most 14 × 80 × 10⁻⁶ and moves the center less than 1.4×10⁻¹³. It maps the square into itself. Its fixed point gives exact cancellation for both pooled measurements. The result concerns this detector at first contact. Storing local measurements or adding new interventions changes the question.
