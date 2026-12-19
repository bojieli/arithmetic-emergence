set -eu
tar -cf - finish.sh summary.py verify.py|mier-connect ssh cloudml 'cd /public-tools/r497; tar -xf -; nohup sh finish.sh >final.log 2>&1 </dev/null & echo $!'
