set -eu
cd "$(dirname "$0")"
clang++ -O3 -ffast-math -std=c++17 pulse.cpp -o pulse
for config in '1 .1 70 600' '1 .1 70 200' '1 .1 60 600' '1 .1 80 600' '1 .05 70 600' '.5 .05 70 600'; do
 set -- $config
 for a in 0 .001 -.001; do
 name=$1_$2_$3_$4_$a
 if [ "$4" = 200 ] && [ "$a" = 0 ]; then cp 1_.1_70_600_0.dat "$name.dat";continue;fi
 (./pulse "$@" "$a" >"$name.part" && mv "$name.part" "$name.dat")&
 done
 wait
 echo "$config"
done
