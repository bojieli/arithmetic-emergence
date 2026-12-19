set -eu
cd "$(dirname "$0")"
clang++ -O3 -std=c++17 -I/opt/homebrew/opt/gmp/include -I/opt/homebrew/opt/mpfr/include -L/opt/homebrew/opt/gmp/lib -L/opt/homebrew/opt/mpfr/lib direct.cpp -lmpfr -lgmpxx -lgmp -o direct
./direct 19 9 1152 20 >control.txt
for n in 19 31 51 101; do for j in 6 7; do echo "$n $j 1152 40"; done; done >tasks
printf '101 6 1536 40\n101 7 1536 40\n' >>tasks
xargs -P 4 -n 4 ./direct <tasks >results.txt
