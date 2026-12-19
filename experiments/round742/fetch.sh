set -eu
(mier-connect ssh cloudml3 -- 'cd /public-tools/r742product && tar cf - 728*.dat'|tar xf - -C product)&
for h in cloudml cloudml2;do
 (mier-connect ssh "$h" -- 'cd /public-tools/r742oblique && tar cf - 730*.dat'|tar xf - -C oblique)&
done
wait
for d in product oblique;do (cd "$d";../../round408/clocks/.venv/bin/python score.py >results.log;cat results.log);done
