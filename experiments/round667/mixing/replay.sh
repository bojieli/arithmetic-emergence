set -eu
py=../../round408/clocks/.venv/bin/python
"$py" basic.py > orbits.txt
"$py" floquet.py > scan.txt
"$py" verify.py > checks.txt
"$py" stability.py > growth.txt
"$py" unpinned.py > finite.txt
"$py" crossing.py > crossing.txt
