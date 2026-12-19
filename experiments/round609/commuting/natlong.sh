set -eu
sed -e 's/240/320/g;s/nat_{f}/nat_far{f}/;s/6)/4)/;s/,.1),(.001,.05)/,.1),(.001,.05),(0,.05)/;s/\x27mixed\x27,\x27pure\x27/\x27mixed\x27/' nativetime.py >natlong.py
scp -O natlong.py cloudml3:/public-tools/r609/
mier-connect ssh cloudml3 -- 'cd /public-tools/r609; OPENBLAS_NUM_THREADS=1 python3 natlong.py'
ssh cloudml3 'cd /public-tools/r609; tar -czf - nat_far*.npz'|tar -xzf -
