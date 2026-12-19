set -eu
mier-connect ssh cloudml 'cd /public-tools/r497; wc -l *log; tail -2 calrun2.log; tail -2 long2.log; ps -p481282,481283,482229,482230 -o pid,etime,rss'
