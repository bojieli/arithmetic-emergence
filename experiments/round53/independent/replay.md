# Replaying round 53

Run `python3 all.py` here to verify stored hashes and recompute the four score files from stored trajectories. Run `python3 verify.py` with a C++17 compiler for independent recomputation of the numerical forecasts and integration sensitivity. It reports relative differences. Hashes are internal and provide change detection. They are not an external registration. All prediction scripts refuse to overwrite existing prediction files.

The GPU code for the primary tests is kick.cu. setup.py produces it from the slab solver with a replacement launch in init.inc. volume.py generates the separate large-volume diagnostics. For CUDA regeneration use a scratch copy with configured SSH access to cloudml and permission for GPU 1. The command below creates a separate working folder under the system temporary directory. Keep the originals for comparison.

```sh
dest=$(mktemp -d)
cp *.py *.cpp *.cu *.inc *.sh *.md *.in *.sha256 "$dest/"
cd "$dest"
python3 setup.py
for stage in discovery extension energy; do
  bash launch.sh kick.cu "$stage.in" > "$stage.txt"
  python3 freeze.py "$stage"
done
python3 predict.py
python3 initial.py
bash launch.sh kick.cu initial.in > initial.txt
python3 freeze.py initial
python3 volume.py
bash launch.sh volume.cu volume.in > volume.txt
python3 all.py
python3 verify.py
```

Actual historical order matters for interpretation. The first-stage score was inspected before the energy-conditioned design, and the second-stage score before the initial-only design. The latter predictors in initial_blind.json need only initial.in and the generated trajectories in the reduced 25-variable oscillator. The extra initial_predictions.json produced after acquisition by freeze.py is the ordinary measured-speed comparator, used for diagnostics.

The four outputs are results.json (discovery plus extension), energy_results.json, initial_results.json and volume_results.json. In the first three, cfg contains multiplicity 5 or 25 for X or W, inverse H, inverse tick, period, duration, encoded kick family and strength, and tag amplitude. Scores called passes refer to the original rest replay. Use new_passes for the energy-conditioned supplement and initial_match for the strictly initial-only trial. The latter has candidate_errors per phase. Primary uses energy, momentum and slowing. Static uses total energy without slowing. Mass_only uses invariant energy without slowing. Slow_only uses slowing at unmodified amplitude. Null uses neither modification.

Rows of the primary GPU data contain the seven configuration values, time, circular energy center, tag offset, carrier and tag core fractions, two phases, two magnitudes, two summed weights and two circular resultant lengths. Volume rows give multiplicity, inverse H, period, encoded launch, time, circular center, linear center, local center, tail fraction, boundary fraction and summed energy diagnostic. Raw files record sampled diagnostics, not all field sites. No random numbers are used. The repeated directions, nearby kicks and mesh variants are related calculations and should not be counted as independent statistical replicates.
