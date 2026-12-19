set -eu
cd "$(dirname "$0")"
py=../../round417/relational/.venv/bin/python
"$py" build.py
clang++ -std=c++17 -mcpu=native -O3 -ffast-math -Wno-return-type wave.cpp -o wave
for widths in '80 100' '140 160' '120'; do
 for tag in weak mixed pure;do
  for w in $widths;do "$py" run.py "$tag" 1 .0625 1000 "$w" 1 & done
 done
 wait
done
