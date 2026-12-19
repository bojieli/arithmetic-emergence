set -eu
cat nonlinear.py|ssh cloudml3 'cd /public-tools/r486; cat >nonlinear.py; cp ../r470/test.cpp .; OPENBLAS_NUM_THREADS=1 python3 nonlinear.py|tee nl.log'
ssh cloudml3 'cd /public-tools/r486; tar -cf - nl.cpp u*.txt'|tar -xf -
