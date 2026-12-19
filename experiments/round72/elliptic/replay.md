# Replaying the ellipse comparisons

The archived data can be scored without a GPU using Python 3 and the standard library. The chart conversion uses librsvg.

```sh
python3 run.py
python3 verify.py
python3 local.py
python3 figure.py
rsvg-convert shape.svg -o shape.png
```

The main script checks frozen data and code hashes before recreating results.json. Verification checks the rotation permutations, obtains a second classification by dot products over all eight angles, recovers widths from measured neighbor ratios and recalculates local rate bounds directly from relative phases. The supplementary script writes local.json with the measured launch peak, center, central derivative, directional field ratios, their mean and difference and estimated Gaussian widths. The derivative and rounded width estimates supplement the original ratio test.

In cases.txt each row is the case index, two widths, peak, nominal boost, rotation flag and three common target observations E, V and B. The first line in each truth file gives the earlier center in lattice units, the earlier energy and the neutral values at the origin, +X and +Y, where the offsets are five lattice steps. Remaining rows use the [earlier format](../../round70/correction/replay.md). The 3D first variation traces are indexed by the same case numbers. Group one contains cases 0–3 and group two cases 4–7. The orientation comparison between the final two cases holds the packet fixed and changes the pilot and detector together. The three illustrative comparisons use cases 0 and 1, 1 and 2, 1 and 3 and the corresponding pairs in the second group.

## GPU rerun

Use a scratch copy and authorized access to GPU 1 on the cloudml SSH host.

```sh
d=$(mktemp -d)
cp *.py *.cu *.cpp cases.txt protocol.md protocol.sha256 analysis.sha256 "$d/"
cd "$d"
python3 setup.py
python3 launch.py spatial
shasum -a 256 spatial*.txt > freeze.sha256
python3 launch.py truth
python3 run.py
python3 verify.py
python3 local.py
```

The construction of cases.txt can be checked separately by compiling design.cpp with a C++17 compiler and running it. Its renamed unused entry point from modes.cpp may elicit a compiler warning. The default archived input avoids machine-dependent rounding. The source digests are integrity checks without independent time certification.
