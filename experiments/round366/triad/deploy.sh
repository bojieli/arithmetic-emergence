set -eu
COPYFILE_DISABLE=1 tar -cf - triad.cu inputs.txt launch.sh | ssh -T -o BatchMode=yes cloudml2 'set -eu;cd /tmp/arith306/energy;mkdir -p triad;cd triad;tar -xf -;nohup bash launch.sh > run.log 2>&1 </dev/null & echo $! > pid;cat pid'
