# A wave probe distinguishes folded geometries with equal ray times

## Setup and ray predictions

Set $N_1(x)=1-0.25\,\mathrm{sech}^2(x/6)$ on $[-12,12]$. On a length-24 interval with coordinate $s\in[0,24]$, let $N_k(s)=N_1((ks\bmod24)-12)$ for k=1,2,4, with constant exterior leads $B=N_1(12)$. The lapse is continuous, with derivative jumps at joins. This profile family is prescribed. No smooth-source admissibility is assumed. An independent smooth periodic example is in the ambiguity study.

Each compressed copy has 1/k of the original integral of any integrable function of the lapse, so the full profile preserves every such integral. With $ds_{\rm spacetime}^2=-N^2dt^2+ds^2$, $e=B/\sqrt{1-v^2}$ and $u=\sqrt{1-(N/e)^2}$, the three integrated densities are $1/N$, $1/(Nu)$ and $N/(eu)$ for light time, coordinate travel time and massive proper time. The 32,768-cell midpoint calculation uses launch speeds 0.15, 0.4, 0.75 and 0.95. At 0.4 the common predictions are 27.518711, 50.439169 and 37.354335. This equality concerns endpoint transits. Intermediate clocks can distinguish the profiles.

## Scattering and derivatives

Take a minimally coupled massive scalar in this static 1+1 geometry. Optical coordinate $d\xi=ds/N$ makes the line element conformal to flat space. For time factor $e^{-i\omega t}$ the Klein–Gordon equation reduces to

$$
f''(\xi)+[\omega^2-m^2 N(\xi)^2] f(\xi)=0.
$$

At midpoints set $d=24/(nN)$, $q=\sqrt{\omega^2-m^2N^2}$, and transfer $(f,f')$ backwards by rows $(\cos(qd),-\sin(qd)/q)$ and $(q\sin(qd),\cos(qd))$. This is exact for piecewise-constant layers. Different layer matrices generally do not commute. Set $K=\sqrt{\omega^2-(mB)^2}$ and impose $(1,iK)$ at the right interface. At the left obtain $a=(f+f'/(iK))/2$, $b=f-a$. Then $t=1/a$, $r=b/a$, and equal exterior leads give $|r|^2+|t|^2=1$, checked to $10^{-10}$ in every call.

At each central sample $\omega=me$, $v=0.4$. Write $\phi=\arg t$. The delay observable is $\partial_\omega\phi$ at fixed m, and the column named proper is $-\partial_m\phi$ at fixed frequency. The derivatives are **not** taken along the line $\omega=me$. The phase includes travel across the entire interval, with interface reference planes and no subtraction of free propagation. Delay describes a narrowband transmitted packet under limited reshaping. The mass derivative requires comparing a family of otherwise identical probes. It is not an independent clock carried by the field.

The short-wavelength phase approximation $\int q\,d\xi$ yields precisely the coordinate and proper ray times under these two derivatives. No turning point occurs in these runs. At finite wavelengths reflection and multiple passages can spoil the approximation. The model with label flat_mass retains the optical length L but uses $mB$ in the mass term everywhere. Its exact transmission is $\exp(iKL)$, so power is zero for reflection and the two derivatives are $L/v$ and $LB^2/\sqrt{e^2-B^2}$. At mass 4 this gives about 68.79678 and 61.93960 for all folds despite identical light propagation to the metric case.

## Numerical checks

At 16,384 cells the ordering effect is visible at moderate mass and decreases at the largest mass tested.

| m | k | Reflected power | Phase delay | Negative mass derivative |
|---:|---:|---:|---:|---:|
|0.25|1|0.027457|56.185085|42.845914|
|0.25|2|0.251323|41.328677|27.655972|
|0.25|4|0.120256|43.622867|30.425823|
|64|1|0.000000056|50.439230|37.354396|
|64|2|0.000002442|50.439387|37.354559|
|64|4|0.000046546|50.439676|37.354963|

For either derivative define $D(h)=\arg(t(+h)/t(-h))/(2h)$ in the selected parameter, then use $[4D(h/2)-D(h)]/3$ with $h=10^{-4}\min(1,m)$. This avoids branch discontinuity at the central phase provided the local phase difference is less than π in magnitude. It can alias at a sufficiently sharp resonance. Across the ten doubled masses 1/8 through 64 and all folds, the largest absolute 4,096-to-16,384-cell changes were below 0.000057 in phase delay, 0.000053 in the negative mass derivative and $7.81\times10^{-7}$ in reflected power. A mesh difference is not a rigorous error bound. Nor does this finite scan prove a uniform short-wavelength limit. Reversing a lossless stack with equal leads preserves complex transmission and reflected power, so these measurements do not uniquely reconstruct geometry.

Run `python3 run.py` with the Python standard library in this directory to write `results.json`. All results are synthetic and dimensionless.
