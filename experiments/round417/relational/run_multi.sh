#!/bin/bash
# R417 one universe, three clocks: A species 1 at rest, B species 2 at rest, C species 1 moving at 0.31 (exact boost).
set -eu
cd "$(dirname "$0")"
h=${1:-2}; dt=${2:-0.25}; T=${3:-200}
name=multi_h${h}_dt${dt}
./.venv/bin/python ic.py $name $h $dt $T 4 -124 124 -102 132 -104 104  1,-52,-30,0,0  2,52,-30,0,0  1,0,60,-31,0.31 > $name.log
./sim3d $name.par $name.ic $name.out 2>> $name.log
rm -f $name.ic
echo done $name
