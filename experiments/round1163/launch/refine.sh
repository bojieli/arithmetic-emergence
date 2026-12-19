set -eu
sed 's/double dt){/double dt,double h){/;s/K=N\/2,L=801/K=N\/2,L=1601/;s/exp(-.5\*i\*i/exp(-.5*h*h*i*i/;s@/12\.;@/(12.*h*h);@;s/atof(argv\[5\]))/atof(argv[5]),atof(argv[6]))/' cycle.cpp >strict.cpp
clang++ -O3 -std=c++17 strict.cpp -o strict
python3 refine.py >refine.log
