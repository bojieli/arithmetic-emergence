set -eu
ssh -T -o BatchMode=yes cloudml2 'cd /tmp/arith306/energy/transfer;tar -cf - run.log $(find . -type f -name "raw?.txt")' | tar -xf -
cat run.log
