set -eu
python3 make.py
clang++ -O3 -ffast-math -std=c++17 uniform.cpp -o uniform
for c in '1 .1' '.5 .05';do
 set -- $c
 for w in 70 60 80; do
 for mode in 2 0 1 3;do
 if [ "$mode" = 3 ] && [ "$1" = .5 ];then continue;fi
 for a in -.001 .001;do
 (f=$1_$2_${w}_${mode}_$a; ./uniform "$@" "$w" 0 "$a" "$mode" >"$f.tmp" && mv "$f.tmp" "$f.dat")&
 done
 if [ "$mode" = 0 ]; then wait; fi
 done
 wait; echo "$c $w"
 done
done
