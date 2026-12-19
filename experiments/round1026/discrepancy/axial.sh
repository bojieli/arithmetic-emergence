set -eu
cd "$(dirname "$0")"
clang++ -O3 -std=c++17 -Wno-return-type ax.cpp -o ax
for tag in mixed pure weak; do
../../round408/clocks/.venv/bin/python -u axial.py "$tag" "$@" &
done
wait
