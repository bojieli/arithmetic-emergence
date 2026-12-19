set -eu
py=../../round408/clocks/.venv/bin/python
"$py" rotor.py >rotor.txt
"$py" memory.py >memory.txt
"$py" compare.py >compare.txt
"$py" plaquette.py >plaquette.txt
