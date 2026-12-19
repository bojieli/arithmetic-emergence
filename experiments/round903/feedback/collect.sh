set -eu
sh snapshot.sh
py=../../round408/clocks/.venv/bin/python
$py score.py >latest.log
$py extended.py >extended.log
cd ../../round923/mask
$py compare.py >latest.log
head -4 latest.log
