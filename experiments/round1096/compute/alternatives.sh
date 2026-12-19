set -eu
../../round408/clocks/.venv/bin/python validate.py
for name in abelian fixed 1096 1097;do for id in 55 67;do echo "$id $name"; done;done|xargs -P 4 -n2 sh solve.sh
