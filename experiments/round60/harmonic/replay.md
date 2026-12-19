# Reproduction and audit

Use Python 3 for offline reproduction from stored data. The scoring script verifies the protocol and frozen forecast hashes, reconstructs all predictions and enforces exact agreement between early neutral coordinates and the corresponding moving trajectories. The verification script additionally replaces the complete second stationary record by the first and checks that all 552 predicted scalar rates in the two stricter alternatives remain exactly unchanged, counting both carrier and tag where available. The stationary data remain necessary for eligibility and comparison to rest at scoring time.

```sh
python3 run.py
python3 details.py
python3 replay_phase.py
python3 margin.py
python3 verify.py
```

The [internal protocol](protocol.md) preceded data acquisition. It is not externally registered. The first forecast generation stopped at an overly broad equality assertion before any moving second-arm trials. The [amendment](amendment.md) records the change. Original code and hashes remain in registered/. The frozen prediction digest is `6ffb393c9234b23cb7b5c9a17f3f5aef1d2568936c2222dbd1f644b7df36e465`.

The data use the R58 layout. Early records are inherited neutral center traces only. The file first_rest.txt is the earlier full stationary control and rest300.txt is the independent second-mode stationary run. Each late file gives radius, axis, nominal speed, source, time since writing, X and W center coordinates, energy diagnostic, nonuniform norm, carrier quadratures and tag quadratures. Auxiliary energies are sampled less often and otherwise contain zeros. The nominal speed in the filename is multiplied by 100. Directions 0, 1 and 2 indicate W, X and equal diagonal. Source indices 0 to 3 are neutral, pilot, positive write and negative write. In results.json speed label 0 aggregates all speeds. The wider subset comprises radii six, eight and ten. Unscreened counts consider only rate errors, passed requires the signal screen, and stable additionally requires no more than a quarter turn of relative phase change from the uninterrupted pilot in motion and at rest. The supplementary details_results.json contains sign decisions and the stricter stationary rate tests.

To regenerate with configured SSH and permission for GPU 1 on cloudml, make a new scratch folder. Keep the original histories for comparison. The forecast step refuses to overwrite its output. The same neutral prefixes used in the previous study are copied intentionally.

```sh
d=$(mktemp -d)
cp *.py *.cu *.md protocol.sha256 replay_phase.sha256 early*.txt first_rest.txt "$d/"
cd "$d"
python3 setup.py
python3 testband.py
python3 launch.py rest
python3 forecast.py
python3 launch.py late
python3 run.py
python3 details.py
python3 replay_phase.py
python3 margin.py
python3 verify.py
```
