set -eu
py=../../round408/clocks/.venv/bin/python
"$py" gen.py
clang++ -O3 -ffast-math -march=native -std=c++17 core.cpp -o core
clang++ -dynamiclib -ffast-math -march=native -O3 direct.cpp -o direct.dylib
for name in sel rnd; do
 for pair in 2_.125 2_.0625 1_.125 1_.0625;do
  h=${pair%_*};dt=${pair#*_}
  "$py" boost.py "$name" "$h" "$dt" 3010 > "${name}_${pair}.txt" &
 done
 wait
done
