set -eu
tar -cf - triad.cu inputs6.txt inputs7.txt run.sh | ssh -T -o BatchMode=yes cloudml2 'set -eu;cd /tmp/arith306/energy;tar -xf -;nohup bash run.sh > run.log 2>&1 </dev/null & echo $! > pid;cat pid;ls ../long/*done || true'
