#!/bin/bash
set -eu
cd "$(dirname "$0")"
P=${PYTHON:-../../round417/relational/.venv/bin/python}
sed -e 's/if(n%lround(1.\/dt)==0)F.save();/F.save();/' -e 's@#include "../../round858@#include "../../round858@' ../../round1002/restore/long.cpp > fine.cpp
clang++ -O3 -ffast-math -mcpu=native -std=c++17 -Wno-return-type fine.cpp -o fine
for q in l p;do for hold in loaded stripped; do "$P" -B fractional.py "$q" "$hold" & ids+=("$!");done; done
for i in "${ids[@]}";do wait "$i";done
