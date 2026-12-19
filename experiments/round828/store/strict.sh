set -eu
py=${PYTHON:-../../round408/clocks/.venv/bin/python3}
"$py" strict.py
sed 's/81900000+100\*L+i/81900000+100*L+i+100000*(1+sensor)/' closed.cpp >rng.cpp
for f in strict rng;do
 clang++ -std=c++17 -O3 -ffast-math -mcpu=native "$f.cpp" -o "$f"
 "./$f" 16 16 6 .9 <../../round819/relax/init.bin >"$f.txt"
done
