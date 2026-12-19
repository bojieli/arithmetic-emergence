set -eu
sed "/^int main()/,\$d" ../../round819/relax/path.cpp >path.hpp
"${PYTHON:-../../round408/clocks/.venv/bin/python3}" timed.py
clang++ -O3 -ffast-math -std=c++17 -mcpu=native timed.cpp -o timed
./timed 32 10 512 1024 <../../round819/relax/init.bin >cooldown.txt
cut -d' ' -f2- cooldown.txt >cool.txt
