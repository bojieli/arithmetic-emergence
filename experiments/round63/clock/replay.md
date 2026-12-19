# Offline scoring and GPU reproduction

Run the following locally in this directory using Python 3. No numerical Python packages or GPU are required to rescore.

```sh
python3 run.py
python3 diagnostics.py
python3 selection.py
python3 carrier.py
python3 drift.py
python3 verify.py
```

The [internal protocol](protocol.md) and receiver code were hashed before running the written trajectories. Forecast SHA-256 was `a482ba1ff2029111905e7ba8ff9a3efec774af78ee1ee51716b467b3887c682f`. The hashes check integrity, without any independent time certification. The [supplementary distortion calculation](common.md) was specified before inspecting the new phases. The [Fourier calculation](selection.md) was introduced after the first few results.

The output results.json contains one record for each of 18 nominal speed, direction and writing time settings. Field s is 100 times nominal speed. The three d codes 0, 1 and 2 identify W, X and the equal diagonal. The age is the write time in ticks, 190 or 270. Radius eight has all eight phase settings and radius six only two opposite signs. In the radius-six entries, all_symbols or all8 tests whether those two signs would fall into the two correct 45-degree bins of the same angle decoder. The six-unit write supplies no independent eight-symbol trial. Diagnostic common-offset and Fourier measurements live in diagnostics.json and selection.json.

The raw files beginning with early have times and the X and W coordinates of the independent neutral energy center. first_rest.txt is the older stationary history of a different harmonic. The nonzero tag in the new moving wave is always initialized independently by the pilot. The late files give radius, symbol index (−1 for the neutral and pilot controls), axis, nominal speed, arm index, time since writing, center coordinates, total energy diagnostic, nonuniform weight, two carrier quadratures and two tag quadratures. The first two indices of the arm are neutral and pilot. The remaining two identify positive and negative rotated writes. Auxiliary energies are sampled less often than phases, with zeros in between. All phase decisions use only the directly measured complex tag and their designated reference. The true angle enters only in scoring.

The verification script separately checks each complex coefficient at writing against half the moving pilot rotated by the programmed angle. It redecodes by maximizing dot product across eight directions and recomputes phase slopes from the phase of consecutive complex products. The prior calibration file remains necessary for reconstruction.

For GPU reproduction with authorized access to GPU 1 on cloudml, use a scratch copy. Rerunning the receiver will not overwrite frozen predictions. Roundoff between machines may affect late traces.

```sh
d=$(mktemp -d)
cp *.py *.cu *.md protocol.sha256 common.sha256 selection.sha256 carrier.sha256 drift.sha256 analysis.sha256 first_rest.txt "$d/"
cd "$d"
python3 setup.py
python3 launch.py early
python3 forecast.py
python3 launch.py late
python3 run.py
python3 diagnostics.py
python3 selection.py
python3 carrier.py
python3 drift.py
python3 verify.py
```

Additional exploratory receivers using the observed neutral phase are specified in [carrier.md](carrier.md). They write carrier.json. Local rate checks and maximum departures since writing are described in [drift.md](drift.md) and write drift.json. Both were added after inspecting some cases. The storage of late data is shared across scores.

For the exploratory readout perturbation bound and summary graph after the main scores, run these commands. The last conversion uses librsvg.
 
```sh
python3 robustness.py
python3 figure.py
rsvg-convert clock.svg -o clock.png
```
