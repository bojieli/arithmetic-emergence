set -eu
c++ -O3 -std=c++17 late.cpp -o late
for tag in weak mixed pure;do
 ../../round408/clocks/.venv/bin/python late.py "$tag" 1 .125 1100 >"$tag.log" &
done
wait
