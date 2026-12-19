set -eu
clang++ -O3 -ffast-math -std=c++17 step.cpp -o step
for c in '1 .1' '.5 .05';do
 set -- $c
 for w in 70 60 80; do
 for s in 200 600;do
 for a in -.001 .001;do
 (n=$1_$2_${w}_${s}_$a; ./step "$@" "$w" "$s" "$a" >"$n.tmp" && mv "$n.tmp" "$n.dat")&
 done
 done
 wait
 echo "$c $w"
 done
 for s in 200 600;do
 ./step "$@" 70 "$s" .001 blank >blank_${1}_$s.dat &
 done
 wait
done
