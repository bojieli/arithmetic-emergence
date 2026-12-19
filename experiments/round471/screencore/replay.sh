# Invoke in this folder with R445 and R466 data next to the remote folder or set R445 and R466.
set -eu
export R445=${R445:-../r445}
export R466=${R466:-../r466}
sh pilot.sh
sh lift.sh
sh desc.sh
sh evo.sh
sh additional.sh
sh long.sh
sh bridge.sh
OPENBLAS_NUM_THREADS=1 python3 verify.py >verify.log
python3 score.py >score.log
