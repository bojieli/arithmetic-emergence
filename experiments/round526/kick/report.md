# R526 — A finite difference can shift the apparent clock period

At h=1.5 and dt=.05 we launched two .39459 profiles with a phase gradient and no contraction or advective term. We varied the nonzero counter components of both field and momentum by ±.005, comparing with R518 rest runs. Both pairs pass the two-cycle and 3% window and detector stability cuts. The primary slow clock disagrees with the kinematic prediction.

| Profile | Speed | Predicted rate | Carrier | Paired slow rate | Relative slow error at starts 200 / 400 |
|---|---:|---:|---:|---:|---:|
| Mixed | .434875 | .900491 | .900396 | .946637 | +5.125% / +4.223% |
| Uniform | .434675 | .900587 | .900496 | .941322 | +4.523% / +3.923% |

Peak readout through 2050. First four numerical columns use start 200. The carrier offsets are −94 and −92 ppm of rest rate. See all cuts and detectors (`../../round518/breath/qualification.csv`).

## Exploratory diagnosis

In the mixed case the two moving log amplitudes separately give periods 775.48 and 800.30. Their difference gives 749.35. Fitting one sinusoid and drift per history and differencing those reconstructions gives 748.92, reproducing a +5.215% excess. In the rest runs the same operation gives 709.56 between 696.12 and 721.16. Interference can bias the fitted frequency, even for stable fits. The reconstructed waves use observations from this experiment, so this check establishes sufficiency only.

Matching each sign separately gives relative errors from −.312% to +.283% across the mixed windows and detectors. Uniform reaches +2.339%. Selecting this analysis after seeing the discrepancy cannot rescue the paired prediction. [R530](../../round530/signed/protocol.md) registers smaller disturbances to test transfer. These comparisons use an imposed common wave operator.

Run qualify.py and individual.py from round518/breath, then synth.py here in the R408 Python environment. See synthetic results (`synthetic.txt`).
