# Reproduce round 55

Use Python 3 and a C++17 compiler. Run `python3 run.py` here for an offline rescore from frozen forecasts and raw data, including the retrospective full-history oscillator. Run `python3 verify.py` for oscillator convergence and recomputation from the early prefix only. Use `python3 whole.py` for the additional whole-motion analysis. In the long subdirectory run the same score and whole-motion scripts. The raw GPU files and frozen forecasts are provided. Hashes reflect internal ordering and integrity, without external registration.

Each results.json run gives cfg with multiplicity 5 for X or 25 for W, inverse H and encoded tilt 20+K. In the main data strong means K at least .61. In long it identifies the steeper of the two repeats. The early method is the primary frozen prediction. Initial uses initial-only slope. Full uses retrospective measurements from the entire history and is a diagnostic. The whole.json comparison is post hoc. The trial-level records retain errors even when a clock fails readout criteria. Summary errors use usable clocks only. A method's pair counts include screening failures in the denominator. The coordinate trace in results.json is a rest baseline. Its pass count is trivially zero because no prediction can be closer than itself.

Primary GPU files give multiplicity, inverse H, inverse tick, circumference, duration, encoded tilt, tag amplitude, time, local center, tag center offset, both radius-five core fractions, carrier and tag phase, both magnitudes, summed energy diagnostic, summed tag weight, both circular resultant lengths, whole energy center, local energy, residual energy and residual energy's mean wrapped displacement from the whole center. The local and external split uses radius 12. No independent radiation detector was used.

To regenerate in a scratch directory, configure SSH access to cloudml and permission for GPU 1. From either study folder run the following. Early and late prefixes are compared for equality on the same machine. Between machines, roundoff may vary.

```sh
dest=$(mktemp -d)
cp *.py *.cpp *.cu *.sh *.md *.in protocol.sha256 whole.sha256 "$dest/"
cd "$dest"
bash launch.sh core.cu early.in > early.txt
python3 forecast.py
bash launch.sh core.cu late.in > late.txt
python3 run.py
python3 whole.py
```
