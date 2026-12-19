set -eu
mier-connect ssh cloudml 'cd /public-tools/r497; cat >ecarchive.py; export OPENBLAS_NUM_THREADS=1; python3 ecarchive.py ec; python3 ecread.py "ec_*.npz" >ec.csv; tar -cf - ec.csv ec-traces.npz ec2.log ec3.log' <ecarchive.py|tar -xf -
