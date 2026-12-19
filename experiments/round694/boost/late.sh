set -eu
py=../../round408/clocks/.venv/bin/python
for name in sel rnd;do
 for pair in 4_.25 2_.125 1_.0625;do
  h=${pair%_*};dt=${pair#*_}
  "$py" boost.py "$name" "$h" "$dt" 40010 > "late_${name}_${pair}.txt" &
 done
 wait
done
