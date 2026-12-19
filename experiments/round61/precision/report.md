# How weak is the earliest arithmetic signal?

A readable phase alone can hide a scaling problem. Consider the exact mixed derivative in the two input amplitudes at zero, for a transversely periodic cell of odd period p and short-hop coefficient c=0.01 in the discrete update. Use the same background and inputs as the Fourier study. Let U be the spatially uniform amplitude. The first input is a counter-frequency wave with y phase slope −b. In the translated coordinate x−b its complex perturbation starts constant in x. Write d_k for its Fourier amplitudes in x. The linearized time step is

$$
d_k(t+1)=\left[1.928+0.004\ln U(t)^2+2c\cos(2\pi k/p)\right]d_k(t)+c[d_{k-1}(t)+d_{k+1}(t)]-d_k(t-1).
$$

Initially only d₀ is one and the preceding perturbation vanishes. For m=(p−1)/2 the coefficient d_m is exactly zero before tick m. At that tick the only shortest path is a succession of m positive shifts, giving d_m=c^m. The other orientation gives the same value for −m. This is an exact path argument in the linearized equation. No inference about arbitrary nonlinear input strength follows.

The final measurement is the first Fourier coefficient over the settings j of the connected response in the first cosine harmonic of z, summed over x and z then divided by p². In the mixed derivative the two cosine projections each contribute one half, and the second derivative of the force is 0.008/U. For second operand m the normalized magnitude at the next update after the second input is therefore 0.002 |d_m/U|.

At periods 5, 11 and 51 the earliest magnitudes are respectively 2.27×10⁻⁷, 4.49×10⁻¹³ and 4.15×10⁻⁵³ per unit product of input amplitudes. Waiting can improve these numbers. Searching delays through 4m raised the best period-51 magnitude to 3.11×10⁻²⁰. These are finite-window results. Near a background zero the linear response may be a poor estimate for finite inputs.

Run python3 run.py to compare the Fourier recurrence with an independent direct position-space evolution and cosine projection at 104-digit precision. The real-space matrix has the same entries here because the cosine potential and position hops are Fourier dual. The initial vectors differ. All 25 odd periods matched within 10⁻⁸⁵ absolute. The earliest path factor was also checked against an exact rational number. This limits one protocol for modular multiplication, without excluding other encodings or implying that nature computes arbitrarily large integers.
