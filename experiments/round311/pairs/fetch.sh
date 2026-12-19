set -eu
ssh -T -o BatchMode=yes cloudml2 'cd /tmp/arith306/energy/pairs;tar -cf - run.log $(find . -type f -name "n??_?.txt")' | tar -xf -
cat run.log
