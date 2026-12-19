# Can a measured loop predict the size and energy of a clock?

With spacing $h=1/n$ and period $p=12n^2$, the code walks the four sides of an $n$ by $n$ square, incrementing the residue by the current horizontal index on each upward step and reversing that increment on downward steps. The return phase in harmonic $r$ measures $B=2\pi r/12$ on the assumed branch $|r|<6$. A larger range requires additional measurements.

## Prediction

Assume the logarithmic wave law with $\alpha=0.1$, unit bare mass and optional internal stiffness $s$. Its continuum transverse derivatives are $D=(\partial_x-iBy/2,\partial_y+iBx/2)$. The axial derivative is ordinary. The equation is
$$
\phi_{tt}=(D^2+\partial_w^2)\phi-(1+sB^2-\alpha\log|\phi|^2)\phi.
$$
For $\phi=A\exp[-\beta(x^2+y^2)/2-\alpha w^2/2+i\omega t]$, cancellation of the quadratic terms requires $\beta^2-\alpha\beta-B^2/4=0$. Normalizability selects the positive root. The constant term and the integrated stationary equation give
$$
\omega^2=1+sB^2+\alpha+2\beta-\alpha\log A^2,\quad
\sigma_x=(2\beta)^{-1/2},\quad
E=(\omega^2+\alpha/2)A^2\frac{\pi}{\beta}\sqrt{\frac{\pi}{\alpha}}.
$$
Energy uses the half-normalized complex scalar convention per unit internal volume. Sign reversal leaves all three measurements unchanged. Changing $s$ preserves width while changing frequency and energy.

## Independent stationary solve

The solver keeps the exact axial profile. It solves the transverse difference equation at fixed central amplitude using extrapolation with momentum 0.85 and step $0.16h^2$. The starting exponent is $0.1+0.35|B|$. The internal eigenvalue is $4sn^4\sin^2(\pi r/p)$. The central equation gives the eigenvalue, and the largest absolute residual divided by A must fall below $2\times10^{-8}$. Both iterates have zero boundary values. A preliminary implementation alternated edge values between iterates and was discarded. Squared intensities in logarithms have a floor of $10^{-95}$. Energy is summed from covariant edge differences, potential and kinetic terms independently of the integrated identity.

The 29 solves vary resolution, harmonic, peak amplitude, stiffness and box size. For $s=0$, $A=1$ and harmonics 0, 1, −2, 3 and 5 at $h=1/8$, maximum relative errors were below 0.175% in frequency, 0.020% in width and 0.385% in energy. Enlarging the box parameter from 6 to 8 at $h=1/4$ for 0, 1 and 5 changed these outputs by less than $2\times10^{-13}$ relatively. The energy identity agreed within $1.1\times10^{-8}$ across all runs. These are numerical consistency checks conditioned on the equation, amplitude, branch and stationary family. They establish neither dynamical stability nor a unique energy law from arithmetic.

Run python3 run.py with a C++17 compiler. Each cfg lists n, r, s, A and box parameter. Predictions and numerical values list frequency, width and energy in that order.
