set -eu
cd "$(dirname "$0")"
py=../../round417/relational/.venv/bin/python
"$py" build.py
clang++ -std=c++17 -mcpu=native -O3 -ffast-math -Wno-return-type wave.cpp -o wave
for tag in weak mixed pure;do
 for w in 60 200;do "$py" pipeline.py "$tag" 1 .0625 1000 "$w" & done
done
"$py" pipeline.py mixed 1 .0625 1000 120 &
wait
