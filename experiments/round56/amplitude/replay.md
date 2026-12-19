# Replay instructions

Use Python 3 and a C++17 compiler. Run `python3 run.py` here and in matched/ to verify hashes and prefix equality and recompute scores from stored GPU traces and forecasts. Run `python3 verify.py` in each directory to regenerate early predictions and repeat with a halved internal step. Run `python3 contrast.py` in the main directory for amplitude comparisons. Run `python3 pilot.py` to compare the optimized GPU diagnostic kernel against the earlier CPU diagnostic of the same GPU evolution. File reference.txt contains the four original R55 K=.92 early traces from the short box. The solver on GPU 1 produces no random numbers.

The main forecast hash was `cf929c7d8b07a404c5620de3f36f58e3c58a1302e6b1499ede12153fbf3a4bcc`. The matched-speed forecast hash was `706163b0f1a18f22a096ffca665230b3e09b450a21c6288a28b412a0d709398d`. Hashes document internal file integrity without external registration.

Configuration fields in results.json give multiplicity 5 or 25 for X or W, inverse H, encoded tilt 20+K, circumference and neutral launch amplitude. In individual runs the early_energy_ratio field is already multiplied by the energy scale F(A0) relative to a unit reference. The diagnostic late_energy_ratio is the unscaled moving-to-matched-rest ratio. Multiply it by F(A0) before comparing the two. The late ratio is never used by the frozen forecast. The primary method is early. Speed_only uses measured speed with unit amplitude. Launch_amplitude supplies measured speed and the correct initial peak. Total uses whole energy with the same local speed. Static and mass_only omit slowing. Full is retrospective. Summary statistics marked unscreened or diagnostic include the rate errors of runs that may have failed the readout criteria. The local_only summary substitutes local tag separation for global separation. Raw data follow the [R55 layout](../../round55/radiation/replay.md) and append neutral peak, local tag offset and fraction of tag weight within radius 12 of the local energy center.

To rerun the CUDA solver use a scratch copy with access to the configured GPU machine. Keep the existing archived data for comparison. From the main study directory run the following.

```sh
dest=$(mktemp -d)
mkdir "$dest/matched"
cp *.py *.cpp *.cu *.sh *.md *.in protocol.sha256 reference.txt "$dest/"
cp matched/*.py matched/*.cpp matched/*.cu matched/*.sh matched/*.md "$dest/matched/"
cd "$dest"
bash launch.sh amplitude.cu pilot.in > pilot.txt
python3 pilot.py
bash launch.sh amplitude.cu early.in > early.txt
python3 forecast.py
bash launch.sh amplitude.cu late.in > late.txt
cd matched
for i in 0 1; do
  python3 tune.py "$i"
  bash launch.sh amplitude.cu "step$i.in" > "step$i.txt"
done
python3 tune.py 2
shasum -a256 plan.md *.in forecast.py amplitude.cu run.py targets.json > protocol.sha256
bash launch.sh amplitude.cu early.in > early.txt
python3 forecast.py
bash launch.sh amplitude.cu late.in > late.txt
python3 run.py
cd ..
python3 run.py
python3 contrast.py
```
