set -eu
cd "$(dirname "$0")"
clang++ -O3 -ffast-math -std=c++17 -Wno-return-type evo.cpp -o evo
for q in W M P 414;do
../../round417/relational/.venv/bin/python -u direct.py "$q" > "$q.evo" &
done
wait
