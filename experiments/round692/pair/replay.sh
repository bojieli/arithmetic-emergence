. ./env.sh
$py predictions.py > predictions.txt
$py initial.py
clang++ -O3 -ffast-math -mcpu=native -std=c++17 evolve.cpp -o evolve
$py evolve.py >evolution.log
$py second.py
$py small.py
sh local.sh
