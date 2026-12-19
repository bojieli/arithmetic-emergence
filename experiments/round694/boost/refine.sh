set -eu
py=../../round408/clocks/.venv/bin/python
for name in sel rnd;do
 "$py" boost.py "$name" 1 .03125 3010 > "${name}_1_.03125.txt" &
 for pair in 2_.125 1_.125 1_.0625 1_.03125; do
  h=${pair%_*};dt=${pair#*_}
  "$py" tangent.py "$name" "$h" "$dt" > "${name}_${pair}.dat" &
 done
 wait
done
