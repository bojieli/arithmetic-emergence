set -eu
ssh -T -o BatchMode=yes cloudml2 'cd /tmp/arith306/energy;tar -cf - run.log $(find . -type f -name "g?_?.txt")' | tar -xf -
cat run.log
python3 run.py --partial
