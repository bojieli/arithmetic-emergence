set -eu
COPYFILE_DISABLE=1 tar --no-xattrs -cf - diag.cu confirm_jobs.txt confirm.sh | ssh -T -o BatchMode=yes cloudml2 'set -eu;cd /tmp/arith306/energy/matched;tar -xf -;nohup bash confirm.sh > confirm.log 2>&1 </dev/null & echo $! > confirm.pid;cat confirm.pid'
