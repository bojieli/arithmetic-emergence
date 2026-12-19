set -eu
for i in 4 5;do (
 scp -O windows.py cloudml$i:/public-tools/r494/
 mier-connect ssh cloudml$i -- 'cd /public-tools/r494; PYTHONPATH=/public-tools/r488/py python3 windows.py' >long$i.txt
 cat long$i.txt
) & done;wait
