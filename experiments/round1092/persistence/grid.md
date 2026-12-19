# R1092 • Resolution checks

Each entry gives the whole-window timing residual in ppm and the smaller retained energy fraction of the two trajectories. The nominal spatial and temporal spacings are 1.25 and .05. Finer space uses 1 and .05. Finer time uses 1.25 and .025. A and C controls were planned with the original runs, with no finer-time C requested. The D refinement was [registered separately](refinement.md) after seeing base-grid outcomes.

|Pair|Base|Finer space|Finer time|
|---|---:|---:|---:|
|PA|-213.00 / 0.98717|-199.17 / 0.98728|-220.48 / 0.98713|
|MA|-132.64 / 0.98763|-124.59 / 0.98771|-138.19 / 0.98763|
|WA|-66.76 / 0.99959|-61.39 / 0.99958|-72.86 / 0.99954|
|PC|+340.67 / 0.02344|+343.40 / 0.02344|—|
|MC|+360.67 / 0.02068|+363.41 / 0.02068|—|
|WC|+336.97 / 0.06961|+340.10 / 0.06961|—|
|PD|+733.65 / 0.96119|+753.19 / 0.96126|+721.85 / 0.96127|
|MD|+454.63 / 0.97359|+465.67 / 0.97361|+449.30 / 0.97360|
|WD|-47.41 / 1.05897|-41.00 / 1.05897|-53.19 / 1.05903|

The 5% amplitude criterion remains required for timing. Both MC and PC miss this criterion at both tested resolutions. No continuum convergence order follows from just one refinement of each step. Full table (`pairs.csv`) · Automated checks (`verified.txt`)
