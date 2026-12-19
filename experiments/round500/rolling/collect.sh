set -eu
for i in 4 5;do (
 scp -O score.py cloudml$i:/public-tools/r494/rolling_score.py
 mier-connect ssh cloudml$i -- 'cd /public-tools/r494; PYTHONPATH=/public-tools/r488/py python3 rolling_score.py' >roll$i.txt
 cat roll$i.txt
) & done;wait
