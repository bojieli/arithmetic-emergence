# Initial tail quadrature correction

Hermite quadrature at 256 nodes loses accuracy far beyond the support of W=12. The W=12 lattice histories used an ordinary Gaussian and are unaffected. W=36 is well resolved by Hermite quadrature on the interval used. For the diagnostic of the initial mismatch use an independent Fourier series with period 2560 and modes up to 10/W, and report its agreement with the actual W=36 data. Include the previously unscheduled r=.95 step check for consistency with the other ratios.
