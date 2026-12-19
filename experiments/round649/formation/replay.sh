. ./env.sh
clang++ -O3 -mcpu=native -ffast-math -std=c++17 sim.cpp -o sim
$py run.py > run.log
$py score.py > initial.txt
$py nearby.py > nearby.log
$py compact.py
$py refine.py > refine.log
$py compact.py
$py export.py >export.txt
sh local.sh
