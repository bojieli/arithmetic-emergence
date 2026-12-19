set -eu
# Run from this directory, using a Python interpreter with NumPy and SciPy
ssh cloudml3 'mkdir -p /public-tools/r490'
tar cf - build.py source.cpp modes.h start.sh more.sh neutral.sh long.py timing.py extra.py refine.py neutral.py run.py | ssh cloudml3 'set -e; cd /public-tools/r490; tar xf -; test -s ../r481/native_1_0.05_600_12000.bin; bash start.sh >start.log; bash more.sh; bash neutral.sh; OPENBLAS_NUM_THREADS=1 python3 long.py >long.log; python3 timing.py'
sh finish.sh
python3 verify.py >verify.txt
python3 orient.py >orient.txt
python3 parity.py >parity.txt
python3 sensitivity.py >sensitivity.txt
python3 dispersion.py >dispersion.txt
