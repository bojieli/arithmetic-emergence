# What can two massive clocks establish together?

Two clock fields can expose a change in their relative rates without knowing elapsed coordinate time. A shared change in both rates can still conceal a change in spacetime geometry. In a blind numerical test, noise of 0.001 per field component allowed detection of all 640 cases of 10% relative drift and only 196 of 640 cases of 2% drift.

## Observable and exact limit

Consider a prescribed 1+1 dimensional metric $ds^2=a(t)^2(dt^2-dx^2)$. A massless plane wave gives a fixed detector the phase $s=kt+s_0$ with unknown constant k. Use s as the sample coordinate. For a linear field L and a logarithmic field G, use the homogeneous equations

$$
u_{i,ss} + [a(t)m_i(t)/k]^2 F_i(u_i)u_i=0,
\quad F_L=1,\quad F_G=1-\log|u_G|^2/13.
$$

This extends the prescribed clock backgrounds from round 29. The two fields have different responses to changes of amplitude. Wherever the divisors are nonzero, define

$$
Q_i=-\frac{\mathrm{Re}(u_{i,ss}/u_i)}{F_i(u_i)},\qquad
R=\sqrt{Q_G/Q_L}=m_G/m_L .
$$

The ratio cancels a, k and any common multiplier in the positive mass scales. A change of R establishes differential drift under the given laws. It cannot identify which clock changed.

For any positive function b, the substitutions $a\to ab$ and $m_i\to m_i/b$ leave both equations unchanged. With matched initial fields and phase derivatives, the entire recorded data agree, even if the clocks drift relative to each other. Causal directions are unchanged. As in round 28 the event statistics also agree if sampling density per physical volume transforms by $1/b^2$. Equal prior probabilities for such matched worlds imply exactly 50% optimal classification accuracy given these data and identical noise laws. Discrimination would require an extra observable or a restriction on the shared drift.

## Estimating a ratio without differentiating noisy records

The detector receives 257 complex readings of each field at equal increments of light phase. It receives no timestamps, phase spacing, initial masses, geometry or drift parameters. Divide each record into eight windows of 32 increments, using a local coordinate z from zero to one in each window. For $w=z^2(1-z)^2$, both w and its derivative vanish at the endpoints. Integration by parts twice gives the window estimator

$$
H_i=\tfrac12\log\left|\frac{-\int_0^1 w''u_i\,dz}{\int_0^1 w F_i u_i\,dz}\right|.
$$

For constant effective rate within the window, $H_G-H_L=\log R$ exactly before quadrature. When the rate varies, the fields weight different parts of the window differently. Cancellation is then approximate. We use Simpson quadrature and fit the slope of the difference against fractional record progress. Constant offsets drop out. This statistic targets monotone drift. Oscillatory changes could have zero slope. A near-zero integral in the denominator would also undermine the method.

## Blind selection with held-out mass pairs

The generator uses coordinate t from −0.5 through 2.75 and fractional progress $p=(t+0.5)/3.25$. Choose a flat background or $a=1+t^2/3$. The four settings are flat with stable masses, curved with stable masses, curved with a shared factor $e^{-0.35p}$, and curved with a shared factor $1/a$. Independently multiply the logarithmic mass by $1+δp$. Set initial amplitude to one and initial phase velocity in t to the initial effective rate am. Randomize the two constant phase origins independently. Add independent Gaussian noise to each real and imaginary component. Light phase marks are exact.

At each noise level use 480 zero-drift calibration records across three mass pairs and four settings. The 457th smallest absolute slope sets the two-sided threshold. Score shuffled records with four different mass pairs and 20 noise repeats per pair per setting for each δ. The decision rule receives only the fields and the calibrated threshold. This is programmatic blinding within a simulation. The force laws and amplitude calibration are known.

| Noise SD | False positives | Detected ±2% | Detected ±10% |
|---:|---:|---:|---:|
| 0.0001 | 18/320 | 640/640 | 640/640 |
| 0.001 | 4/320 | 196/640 | 640/640 |
| 0.005 | 15/320 | 39/640 | 193/640 |

At the largest noise, detecting 2% drift was close to the false positive rate. The nominal calibration target of 5% does not guarantee that rate under changed masses. The JSON includes sign-specific rates and approximate Wilson intervals conditional on the calibration threshold. Repeated observations share deterministic histories. The intervals summarize simulation variability and do not account for model uncertainty.

## Checks and scope

For selected mass scales, flat and exactly compensated curved records agreed to within $2\times10^{-16}$ before noise. Doubling the fourth-order Runge–Kutta resolution changed the checked curved samples by less than $4\times10^{-9}$. Run python3 run.py to reproduce results.json. A clean rerun matched byte for byte.

These probes are distinct equations in a prescribed geometry. The experiment assumes a stable dimensionless logarithmic coefficient, known field normalization and homogeneous probes. It provides a consistency test for massive clocks and leaves the physical source of a universal rate standard open.
