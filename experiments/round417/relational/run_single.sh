#!/bin/bash
# R417 single-clock universes: rest and exactly boosted packets, both species. CPU only.
# usage: run_single.sh sp v h dt order [T]  -> s{sp}_v{v}_h{h}_dt{dt}_o{order}.{out,meta.npz,par,log}
# box half-width = 72 rounded up to a multiple of h; the w range is extended by the distance travelled.
set -eu
cd "$(dirname "$0")"
sp=$1; v=$2; h=$3; dt=$4; o=$5; T=${6:-300}
name=s${sp}_v${v}_h${h}_dt${dt}_o${o}
hw=$(./.venv/bin/python -c "import math;h=$h;print(math.ceil(72/h)*h)")
whi=$(./.venv/bin/python -c "import math;h=$h;print($hw+math.ceil($v*$T/h)*h)")
./.venv/bin/python ic.py $name $h $dt $T $o -$hw $hw -$hw $hw -$hw $whi $sp,0,0,0,$v > $name.log
./sim3d $name.par $name.ic $name.out 2>> $name.log
rm -f $name.ic
echo done $name
