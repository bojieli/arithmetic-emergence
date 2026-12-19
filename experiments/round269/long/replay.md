# Reproduction

Use Python 3. The precomputed inputs and trajectories are sufficient.

~~~sh
set -e
shasum -a 256 -c protocol.sha256
shasum -a 256 -c data.sha256
python3 run.py
~~~

For an authorized CUDA rerun use a copy without raw.txt. Run python3 prepare.py then python3 acquire.py to build the bundled code and acquire on GPU 1 of cloudml. The raw format and detector follow [R267](../../round267/quartic/replay.md). The soft and hard flags mean retaining the AA and BC forced modes, respectively. Both partial cases and the unprepared cases are compared with the **complete** prepared reference to identify the contribution of each change. Relative error is a prediction metric only on complete prepared states. A signed phase-cycle response above the resolution threshold is judged separately from drift of any one launch. Local integrity hashes are included.
