# Replaying the collision study

## Offline measurements

Run `python3 score.py` here with Python 3. It reads the full trajectory text and the entire projected W axis from each corresponding binary recording. It recomputes axial overlap, the clock phase age, the profile phase age, the charge trajectory and its velocity-dependent comparison. Independent reproduction of the site sums requires a rerun. In coast run `python3 score.py` for the extended analysis.

The binary layout is native little-endian double pairs (real, imaginary) at all m=5dL periodic samples of the central magnetic tile for each of 221 consecutive observations, with physical interval .1. The text starts each sample with D and the raw tick. Numbering the following entries from zero, entries 0,1 are canonical intensity and signed charge density. Entries 8 and 9 are maximum combined absolute field and maximum neutral magnitude. Entries 10–13 are charge and intensity centers and circular resultants. Entries 18–19 are the complex signal linearly interpolated at the charge center. Entries 32–33 are the fractions of intensity and signed charge in the ball of radius four about the nearest axial site. In the coast version entry 5 is the average neutral norm and entries 48–49 give the corresponding slab norm per volume and slab peak. Signed charge and canonical intensity are separate observables. Neither is a total energy fraction.

## Replaying a three-dimensional launch

Use a CUDA compiler, a reserved compatible GPU, Python 3 and system LAPACK. From this directory, e.g. for a d2 L40 pulse propagating in the positive axial direction,

```sh
python3 inputs.py d2L40g32a50p replay1
nvcc -std=c++17 -arch=native -O3 collision.cu -o replay1/sim
(cd replay1 && ./sim <launch.txt >d2L40g32a50p.txt && mv aperture.bin d2L40g32a50p.bin)
```

Expose only one authorized device. The record is expected to have 221 D lines and no STOP line. Repeat in a fresh folder with d2L40g32a0p for the rest reference. The scoring script expects both pairs of files together in its working directory. For a coast case use coast/coast.cu, a name with a pulse-type suffix, and the coast score script in a directory with the parent score.py. Work in fresh directories to preserve the archived inputs. Full arrays alone cost approximately 72m³ bytes. Provision additional space for reductions and launch synthesis. On d6 L36 the arrays require about 90.7 decimal GB.

The first number is d, L denotes side, g is 1000 times γ, and a is 100 times absolute incident amplitude. In Stage 1 p or n indicates the direction of propagation. In the coast study p or n is the sign of amplitude and suffix 1 or 2 denotes the Gaussian or derivative Gaussian. The second study always propagates in the positive axial direction. These conventions differ deliberately and records are in distinct folders. The inputs module independently builds the actual stationary spectral table and coordinate basis. It does not use any previous moving preparations. In the CUDA source the legacy separable initial array is overwritten by the full radial synthesis before evolution.

Hardware-specific acquisition scripts use the original assigned devices, dates and upstream shared SSH helper. They are not needed for either of the above replay modes.

For the earlier collision use early/early.cu with the same input generator and name convention as the positive-propagation Gaussian coast. Its binary stream contains two consecutive length-m complex lines per observation, first the tile and then the point detector. Its working directory must have sibling coast and the parent score.py for full scoring. The portable subdirectories include complete offline subsets with no outside source dependencies. Full analysis commands and coverage are in the respective reports. Signed amplitude halves and sign-averaged observations are diagnostics of the same records.

The initial plan file was appended with the observation specification after the pilot and before scoring. initial.md is the exact first version. Its digest matches the plan.md entry in plan.sha256. The later version is in observer.sha256. Timestamp and SSH helpers are archival provenance and not replay prerequisites. GPU commands were dispatched on cloudml2. Later CPU analysis used a temporary private directory on cloudml.
