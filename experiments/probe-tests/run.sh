#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -f "$tmp/probe"; rmdir "$tmp"' EXIT
c++ -O3 -std=c++17 experiment.cpp -o "$tmp/probe"
for i in 1 2 3; do "$tmp/probe" "$i" > "$tmp/$i" & done
wait
echo 'N,strain,drift_speed,beta,amplitude,polarization,background_density,measured_speed,predicted_speed,max_sampled_relative_energy_error' > results.csv
cat "$tmp/1" "$tmp/2" "$tmp/3" >> results.csv
rm "$tmp/1" "$tmp/2" "$tmp/3"
