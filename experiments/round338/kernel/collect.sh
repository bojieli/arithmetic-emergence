set -eu
ssh -T -o BatchMode=yes cloudml2 'cd /tmp/arith306/energy/kernel;test -f done && tar -czf - run.log raw?.txt' | tar -xzf -
test -f raw3.txt
python3 run.py
python3 details.py
