set -eu
ssh cloudml3 "mkdir -p /public-tools/r478"
ssh cloudml3 'cd /public-tools/r478; for f in launch.py radial.py balance.py sol1.0.npz direct.cpp dipfine_0.388_4.npz; do cp ../r466/$f .; done; sed "s/for w in .*/for w in [.388]:/;s/for N in .*/    for N in [4]:/;s/^        for N/    for N/;s/fine_/dipfine_/" ../r466/export.py >ex.py; cat ex.py; python3 ex.py'
