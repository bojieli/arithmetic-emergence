# Offline replay

Use a Python 3 interpreter with the standard library. The acquisition used Python 3.15 locally. Different floating-point implementations can affect exact hashes.

```sh
python3 run.py
python3 verify.py
```

The first command verifies recorded code and forecast hashes, reproduces the scalar forecasts and rewrites results.json from the archived raw files. The second checks a 12-neighbor derivative and complex-mode projection by independent finite differences. It then recomputes all spatial clock errors using ordinary regression on unwrapped phase differences and all class decisions by dot products. These verifications compare the measured trajectories and analysis with independent calculations. They do not rerun the full GPU integration.

The files beginning with spatial contain time relative to the write, neutral center X and W, two neutral carrier quadratures and two tag quadratures. The last two columns before the write contain only the neutral noise floor. Files beginning with truth contain radius, angle index, direction, nominal launch speed, arm index, time since writing, X, W, energy diagnostic, nonuniform weight, two carrier quadratures and two tag quadratures. Arm zero is the neutral control and one is the moving pilot. Two and three are opposite written phases. Energy diagnostics on the nonneutral arms are sampled sparsely, with zeros between. Times in times.log are elapsed seconds per acquisition including remote connection, compilation and data transfer. The data arrays in results.json group all four tested symbols by speed, axis and age in ticks.

## New simulation

The commands below assume authorized access to GPU 1 on the original cloudml SSH host. Run in an empty scratch copy to preserve the original predictions. The GPU updater is in double precision. Rounding can vary by device. No external timestamp is claimed for the forecasts.

```sh
d=$(mktemp -d)
cp *.py source.cu first_rest.txt protocol.md protocol.sha256 analysis.sha256 "$d/"
cd "$d"
python3 setup.py
python3 launch.py spatial
python3 forecast.py
python3 launch.py truth
python3 run.py
python3 verify.py
```

To regenerate summary.json, forecast.svg and the displayed PNG, use these commands. Only PNG conversion uses an external program, librsvg.

```sh
python3 summary.py
python3 figure.py
rsvg-convert forecast.svg -o forecast.png
```

The companion calculation in summary.py is exploratory. It removes each known input rotation, measures complex and magnitude errors and compares the two opposite pairs. Complex and opposite-pair mismatches are divided by the RMS magnitude of the spatial forecast. This diagnostic uses labels to quantify errors and did not enter the receiver.
