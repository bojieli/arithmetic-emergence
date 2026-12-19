# Replaying the experiment

The primary and supplementary scores require only Python 3 with the standard library and the accompanying data files. Run in this directory.

```sh
python3 run.py
python3 verify.py
python3 inverse.py
python3 recover.py
```

The first command recomputes results.json. The second independently checks all classifications using complex dot products and redoes the pairwise lower bounds using direct regression on relative phases. The last two commands regenerate inverse.json and recovered.json. The latter files describe a [retrospective three-observable extension](inverse.md). The forecast and source digests are internal integrity checks without external certification.

The columns in cases.txt are the zero-based case, transverse width, peak amplitude, nominal boost, unrounded and reported energy and initial velocity pairs, two projected amplitudes, and the amplitude and nominal boost inferred from reported energy and velocity. The unrounded observations are predictions from the two-slice factorized calculation, independently measured in the target simulations. Indices 0 to 3 and 5 to 8 form the factorial study. The remaining cases 4 and 9 are matched to 0 and 5, respectively.

The first row in each truth file stores the preceding W center in mesh units and corresponding energy. Subsequent rows give radius, symbol index, direction, nominal boost, arm, time since write, X and W centers in physical units, energy diagnostic, nonuniform weight, two carrier quadratures and two tag quadratures. Arm 0 is neutral, 1 is the pilot, and 2 and 3 are opposite writes. Nonneutral energies are sparsely sampled. The raw headers round the nominal boost for display. Calculations use the original launch precision. Each spatial or recovered file gives time since write, two center coordinates, and the two carrier and two tag quadratures. Tag quadratures before writing are neutral controls. The reduced file gives the case, method (0 for profile projection, 1 for energy and velocity), tick after writing, W center and two quadratures each of carrier and tag.

## Recreating the forecasts and trajectories

Use a new scratch copy and authorized access to GPU 1 on the cloudml SSH host. A C++17 compiler is needed to regenerate the reduced predictions. cases.txt can also be rebuilt by compiling design.cpp and redirecting standard output into cases.txt. Rebuilding these inputs may alter floating-point values and the original integrity hashes. The stationary profiles and the Krylov solver come from [the earlier axial reduction](../../round65/modesum/replay.md).

```sh
d=$(mktemp -d)
cp *.py *.cpp *.cu cases.txt profiles.* protocol.md protocol.sha256 analysis.sha256 inverse.md "$d/"
cd "$d"
python3 setup.py
c++ -std=c++17 -O3 reduced.cpp -o reduced
./reduced > reduced.txt
python3 launch.py spatial
shasum -a 256 spatial*.txt reduced.txt > freeze.sha256
python3 launch.py truth
python3 run.py
python3 verify.py
python3 inverse.py --setup
python3 inverse.py --generate
shasum -a 256 inverse.md inverse.py inverse.cpp recover.py inversion.txt inverse.json > inverse.sha256
python3 recover.py --generate
```

The inverse.cpp and design.cpp programs include the previous mode solver with its entry point renamed and unused. Some compilers warn about the implicit end of that unused function. These two programs have their own entry points.

To regenerate the graph from results.json and the raw trajectories, run `python3 figure.py` followed by `rsvg-convert pairs.svg -o pairs.png` with librsvg installed.

The supplementary window scan in `python3 windows.py` writes windows.json. It recomputes the lower bound using a range of fit durations and checks both endpoints against the original estimates. This scan was added after the main results.
