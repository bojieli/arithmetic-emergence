# Reproduction

All analysis is local with Python 3. In this directory run the following to recompute forecasts from the prewrite data, score against late histories and verify the supplementary band and numerical checks.

```sh
python3 run.py
python3 aggregate.py
python3 velocity.py
python3 figure.py
python3 verify.py
```

The solver files contain no random inputs. Forecasts were frozen after measuring neutral motion through time 60 and stationary write trajectories. The internal SHA-256 for the primary prediction is `5455998bbc30266c7fbfc3faa9bd42be729e9d73ab5c696670bf0951e1582cfa`. Hashes record file integrity and provide no external timestamp. The supplementary band alternatives were recorded after the primary forecasts while acquiring moving data, before inspecting those late trajectories.

Data files beginning with early contain times from 0 through 60 and two Cartesian components of the independent neutral center. The number in their names is 100 times nominal launch speed, followed by 0 for W, 1 for X or 2 for the diagonal. Files beginning with rest are labeled with the tick of the stationary write. Moving files beginning with late contain all records including their own neutral prewrite check.

In each full data file, columns are radius, axis, nominal launch speed, source index, time relative to the write, two center coordinates, total energy diagnostic, total nonuniform weight, two carrier quadratures and two tag quadratures. Source indices 0 to 3 are neutral, pilot, positive write and negative write. Zeros in the auxiliary energy and weight columns outside sampling times are placeholders. Every phase is recorded on every tick. overlap.txt contains previous stationary histories for radii four, six and eight.

The main results.json includes each observed and predicted slope and the count of usable trials. In summary, label 0 means all speeds and wide means radius at least six. Threshold-only counts ignore readout failures, passed includes them and stable adds the quarter-turn criterion. A diagnostic's raw phase slopes can be meaningless when the readout fails. The supplementary diagnostics_results.json reports the linear-band tests, differential and sign decoding counts. In the latter, sparse counts the number passing the three selected readouts. Continuous counts those passing every late tick. The labels equal and age represent the two stationary write times.

For raw CUDA reproduction on the authorized host with GPU 1 access, use a new scratch directory. Keep the previously stored histories for comparison. Predictions are written in exclusive-create mode. The acquisition script skips files that already exist.

```sh
d=$(mktemp -d)
cp *.py *.cu *.md protocol.sha256 bands.sha256 overlap.txt "$d/"
cd "$d"
python3 setup.py
python3 launch.py early
python3 forecast.py
python3 bands.py
shasum -a256 bands.json > band_freeze.sha256
python3 launch.py late
python3 launch.py rest
python3 run.py
python3 aggregate.py
python3 velocity.py
python3 figure.py
python3 verify.py
```
