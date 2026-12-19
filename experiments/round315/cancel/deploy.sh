set -eu
COPYFILE_DISABLE=1 tar -cf - triad.cu inputs48.txt inputs60.txt pairrun.sh | ssh -T -o BatchMode=yes cloudml2 'set -eu;cd /tmp/arith306/energy;mkdir -p cancel;cd cancel;tar -xf -;nohup bash pairrun.sh > run.log 2>&1 </dev/null & echo $! > pid;cat pid'
