set -eu
sed 's/int div/double div/;s/atoi(argv\[4\])/atof(argv[4])/;s/%.17g %d/%.17g %.0f/' leak.cpp >small.cpp
clang++ -O3 -ffast-math -std=c++17 small.cpp -o small
python3 extend.py >extend.log
