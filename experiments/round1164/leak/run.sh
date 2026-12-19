set -eu
shasum -a 256 -c freeze.sha256
python3 make.py
clang++ -std=c++17 -O3 -ffast-math leak.cpp -o leak
python3 run.py
