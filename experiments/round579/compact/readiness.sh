set -eu
mier-connect ssh cloudml2 'cd /public-tools/r579; cat status; if test -f log; then wc -l log; fi; ps -p 884076,883950,884876 -o pid,ppid,etime,args;cd /public-tools/r578;tail -2 gpu1.log'
