set -eu
COPYFILE_DISABLE=1 tar --no-xattrs -cf - motion.cu profile20.bin pilot_jobs.txt launch.sh | ssh -T -o BatchMode=yes cloudml2 'set -eu;cd /tmp/arith306/energy;mkdir -p matched;cd matched;tar -xf -;nohup bash launch.sh pilot > run.log 2>&1 </dev/null & echo $! > pid;cat pid'
