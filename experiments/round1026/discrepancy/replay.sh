set -eu
cd "$(dirname "$0")"
clang++ -O3 -std=c++17 -Wno-return-type ../../round976/stationary/wave.cpp -o wave
clang++ -O3 -std=c++17 -Wno-return-type ../../round1019/center/mono.cpp -o mono
for tag in mixed pure weak;do
../../round408/clocks/.venv/bin/python -u calc.py "$tag" > "$tag.log" &
done
wait
for tag in mixed pure weak; do
    ../../round408/clocks/.venv/bin/python decompose.py "$tag" > "$tag.shares"
done
../../round408/clocks/.venv/bin/python same.py > same.log
cat same.log
