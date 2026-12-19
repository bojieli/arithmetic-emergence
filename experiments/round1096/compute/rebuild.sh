set -eu
cd "$(dirname "$0")"
clang++ -std=c++17 -O3 -framework Accelerate chain.cpp -o chain
printf '55 native\n67 native\n'|xargs -P 2 -n2 sh solve.sh
sh alternatives.sh
printf '55 ordered\n67 ordered\n'|xargs -P 2 -n2 sh solve.sh
sh shift.sh
sh micro.sh
sh replay.sh
