# R1195 | Adding envelope motion at unchanged width

**The light packet retains its signal and fails timing on all three detectors.** Its worst nominal interval reaches −6265.12 ppm, close to [R1182](../../round1182/light/report.md) without envelope motion at −6263.67. Across all qualifying nominal intervals, the paired RMS change is 3.25 ppm. Contracting the envelope at the same advection setting changes rates by 3191.40 ppm RMS. See the [four-launch comparison](../../round1196/advection/report.md).

The [protocol](protocol.md) uses the same CUDA source as [R1185](../../round1185/light/report.md), with pad=0 instead of 3. Wz²=4900 in the Gaussian and in the velocity term v z/Wz² times displacement. The amplitude, rate, phase and transverse width stay fixed. The cloudml2 GPU4 run used h=2/3, dt=.05, T8000, v=1/√5. It was the only launch for this round. The nominal matched slope is −3085.00 ppm against R1159 rest.

|Detector|Worst ≥1000 ppm|Events|Worst ≥3000 ppm|Whole ppm|
|---|---:|---:|---:|---:|
|Nominal|−6265.12|6162–7281|−3763.51|−2728.50|
|Direct centroid|−6251.46|6164–7283|−3765.35|−2724.82|
|Delayed|−6252.11|6171–7290|−3765.84|−2730.70|

11,826,335 of 11,919,403 nominal pairs exceed 500 ppm. All 3,501,981 nominal pairs separated by at least 3000 proper units exceed it. All three detectors (`k1-receivers.csv`) pass amplitude, speed and phase-step checks. The delayed detector uses only previously available measurements through the query and ends at 7986. Replacing eight with twelve axial interpolation sites changes the peaks by less than .000001 ppm. Maximum direct centroid step drops from .87371 in R1182 to .48257. The measured direct slope is .44784755 and delayed slope .44777895.

Late median E100 is .79597 of the 17.49776 launch energy. All 21 late current samples exceed .1 and the median relative k2 amplitude is .02970. Minimum moving nominal amplitude is 2.156 times the initial value. Nominal results (`nominal.log`)

The independent audit (`axial.audit`) checks all ten recorded channels at launch, sensor interpolation, E100 reduction and discrete energy to relative 1.04×10⁻¹². Independent prefix checks (`verified.log`) confirm all three eight-site rate extrema. The 630,315,296-byte output remains on cloudml2 at /dev/shm/r1195/axial.bin. Checksums (`axial.raw`) · [Local replay](replay.sh)
