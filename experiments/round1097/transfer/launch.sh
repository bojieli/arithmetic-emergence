set -eu
clang++ -O3 -ffast-math -mcpu=native -std=c++17 transfer.cpp -o transfer
run(){
 name=$1;shift
 ./transfer 2 .2 150000 30000 4 "$@" <../../round654/formation/gaussian_1e-05.bin >"$name.txt" 2>"$name.wave"
}
p=../../round1087/angular/pol.bin
run wide 0 800 .25 "$p" & a=$!
run second 0 800 .25 ../../round1090/source/p1090.bin & b=$!
run original 0 400 .25 "$p" & c=$!
run free 1 800 .25 "$p" & d=$!
wait "$a"; wait "$b"; wait "$c"; wait "$d"
