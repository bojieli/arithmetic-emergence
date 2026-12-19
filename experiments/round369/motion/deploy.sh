set -eu
COPYFILE_DISABLE=1 tar --no-xattrs -cf - motion.cu profile16.bin profile20.bin jobs.txt launch.sh | ssh -T -o BatchMode=yes cloudml2 'set -eu;cd /tmp/arith306/energy;mkdir -p motion;cd motion;tar -xf -;nohup bash launch.sh > run.log 2>&1 </dev/null & echo $! > pid;cat pid'
