# Reproducing the clock encounter

Run from this directory. For archived data use a recent Python 3 with the standard library. The analysis needs no network or GPU. The original local interpreter was Python 3.15. Numeric low bits can depend on the math library. The last command uses rsvg-convert for PNG output.

```sh
python3 run.py
python3 tangent.py
python3 ticks.py
python3 polar.py
python3 audit.py
python3 figure.py
```

The primary analysis checks source and protocol hashes and the 37 trial definitions. The supplementary scripts check their respective frozen inputs. To verify archived files before regeneration use the following.

```sh
shasum -a 256 -c protocol.sha256
shasum -a 256 -c tangent.sha256
shasum -a 256 -c ticks.sha256
shasum -a 256 -c data.sha256
```

The design is recorded in protocol.md. Additional diagnostics were specified in tangent.md and tick.md after the first primary results. These are local file hashes, without external timestamp certification. The audit, model and chart are exploratory analysis code.

## Reading the data

Files raw0.txt through raw36.txt contain 41 rows per case at eight-tick intervals. Each row begins with the case ID, tick, nearest nominal longitudinal lattice index, energy, its X, Y and W centers, action and its X, Y and W centers. These are followed by 25 quadruples for longitudinal offsets −12 through +12. Each contains the real and imaginary parts of the measured harmonic, the source-only cycle-averaged field and its transverse derivative. The centers are periodic angles converted to physical coordinates. The analyst unwraps W relative to the nominal trajectory. The energy uses a centered velocity, with the source held constant on the observation interval.

For tangent trials raw100.txt through raw138.txt the four energy columns hold the real and imaginary coefficients of a whole-packet projection and two zeros. Source field and gradient placeholders are zero and ignored. The raw200.txt through raw205.txt controls record each tick in the same tangent format. Cases and signed contrast conventions appear in cases.py, tangent.py, ticks.py and methods.md. Each run with zero strength serves as reference for following runs in its group. The first label in the primary contrasts names parity under reflection of the transverse source offset, the second parity under reversal of source strength. The tangent analysis first orients the X response toward the source, then contrasts source strengths. The all-tick analysis uses only a positive transverse offset.

## New simulation

For a fresh run use a separate scratch directory with the supplied scripts, hashes, source, protocol files, prior.json and cases.json. Omit raw*.txt, output files and times.log. Existing raw files are skipped. The launch scripts use an SSH alias cloudml, a host with nvcc on its path, and GPU index 1 exclusively selected by CUDA_VISIBLE_DEVICES. They send source and arguments through standard input/output with unique temporary build directories. Configure your own authorized host and GPU if replicating elsewhere, and record any changes to the checked driver separately. The original device reported NVIDIA M403. Each run compiled a binary for its native architecture with double precision. The 82 sequential acquisition calls took about 555 seconds including build and SSH overhead.

```sh
python3 setup.py
python3 make_tangent.py
python3 launch.py
python3 run.py
python3 tangent.py --generate
python3 ticks.py --generate
python3 polar.py
python3 audit.py
python3 figure.py
```

The two construction scripts generate force.cu and tangent.cu from the included R77 source and local extensions. They are optional when using the included generated sources. The all-tick driver changes only the tangent observation cadence and expected output length. The included design.py and response.py support packet construction using the earlier tuning in prior.json. Import them via cases.py. Running design.py as a standalone program writes the earlier experiment's settings.
