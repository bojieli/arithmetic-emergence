set -eu
sh snapshot.sh
py=../../round408/clocks/.venv/bin/python
$py score.py |tee latest.log
for folder in 908/dipole 911/transfer 919/positions;do
 cd ../../round$folder
 $py score.py |tee latest.log
done
