# R987 · Which parts of the drive determine clock age?

A discrete adjoint predicts all 18 R984 first-order age means within .0005 microtime of the independent numerical first variation. The common zero-area condition cancels a point clock's leading age shift. It still leaves the waveform weighted by each finite receiver's changing sensitivity. In P, shifting the same 552-unit pulse across the allowed time span changes corrected age from −5984 to +5634 microtime and gives **14 zero crossings**.

![Onset sweep](delay.svg)

The sweep fixes the age measurement at 2096–2176 and varies the pulse start from 155 to 1259 in steps of one. Each point is an adjoint prediction. Delaying the pulse also changes how much time remains until evaluation. Values (`delay.csv`) and extrema (`sweep.txt`).

## Calculation

Take the R976 radial grid h=1 and dt=.0625. At first order only the monopole contributes to the central measurement. The free part is B(t,0)=b(t), B(t,r)=[H(t+r)−H(t−r)]/(2r), H′=b. With F including vacuum and M the folded graph operator, the scattered tangent follows

    y″ = Δy − Df(F)[y+B]
    Df(F)[w] = ½ M[F²] w + F M[F w].

The isolated reference, R941 five shape coefficients, launch axis and time sampling are held fixed. Compute the center costate from the derivative of the isolated inverse age at each scored sample divided by 81. The uncorrected projected phase contributes directly at these times. At g=0 the perturbation of the corrected accumulator is δC minus the trapezoidal sum of δg dC. Each segment therefore receives the sum of all later age weights. Differentiate each normalized feature, subtract the isolated feature derivative times phase perturbation, and fold the resulting 125 real components onto 65 representatives. Symmetrize the two 16-knot interpolation derivatives as in R976. No perturbation touches the initial body in the tested pulses.

[adj.cpp](adj.cpp) reverses the actual leapfrog recurrence. It uses the transpose of the radial stencils, including the special center row, and the transpose of the folded adjacency, which need not be symmetric. Each time step sends the adjoint of the free forcing at positive radius into H at two times with opposite weights, and the central term directly into b. This gives two arrays per readout in each kernel file. For the supplied support H=b=0 before 155, one computes

    δage = kernel.B · b + kernel.H · H.

The output is in simulation time. Only positive-time entries are needed. The spatially extended impulse at a given time can depend on a later *free center arrival label*. This is a specification of the initial shell. The offline adjoint does not describe online causal access to future arrivals. Forward state checkpoints are kept in memory every 192 steps and recomputed within each block. Saved source and kernel arrays use about 16 MB of disk.

## Direct validation

Each row uses the same observer window and the R984 pulse ending at 1811. Numbers give raw and corrected odd microtime. Through this order odd means half the difference of opposite launch signs. The response is linear in ε=.0031655.

| Stretch | W | M | P |
|---|---:|---:|---:|
| 1 | −77.74 / −57.96 | +3479.99 / +652.03 | +2781.52 / +2321.96 |
| 2 | −2356.83 / −435.82 | −9649.32 / −2171.86 | −7571.13 / −8672.37 |
| 3 | −3786.47 / −193.77 | +7399.29 / +2322.48 | +6168.36 / +8604.28 |

The wave adjoint differs from directly contracting the analytic observation derivative with R984 forward perturbations by less than .000004 microtime. Replacing H by trapezoidal integration of b changes predictions by at most .00052. These are discrete solver consistency checks. Readout contractions (`source.txt`), adjoint checks (`validate.txt`), R984 direct values (`../../round984/stretch/aligned.log`).

## Cancellation and frequency

For P at stretch 2 the three separate signed corrected contributions are −458789, +754997 and −304880. Their unit-clock counterparts sum to zero. Removing that counterpart from each leaves −2957, −4723 and −992. At stretch 3 the corresponding remainders become +3863, +5817 and −1075. The first two terms reinforce each other and reverse sign. A slower drive need not reduce memory in these finite experiments.

For a frequency diagnostic, integrate H by trapezoidal quadrature in the adjoint and expand the resulting time weights and waveform on 155,1811) in a discrete Fourier series. A single Fourier contribution is the real cross product of kernel and waveform coefficients, including negative frequencies. The second harmonic, period 828, contributes −6510 and +5623 to corrected P for stretches 2 and 3. Including the first eight harmonics yields −8400 and +8625. For stretch 1 they give +2888 versus +2322. Shorter components at harmonics 24 and 29 contribute +616 and +555 before cancellation by other bands. The corrected P kernel has a strong component near period 59.1 and sampling harmonics. Despite this, all components with periods below 20 contribute under 4.1 microtime in absolute sum for these smooth drives. The 828 and 552 bins bracket the long M/P breathing periods seen in R858. Finite-window Fourier bins alone do not identify a normal mode. [Band decomposition (`bands.txt`)

[Protocol](protocol.md). Run `sh round987/adjoint/replay.sh` from project root. Run `bash round987/adjoint/run.sh` first to recompute kernels from R984 using clang++ and the local R417 environment. R989 uses these kernels for a separate nonlinear cancellation test.
