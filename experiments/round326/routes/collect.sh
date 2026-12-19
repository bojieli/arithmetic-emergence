set -eu
ssh -T -o BatchMode=yes cloudml2 'cd /tmp/arith306/energy/routes;test -f done && tar -czf - run.log raw?.txt' | tar -xzf -
test -f raw3.txt
python3 run.py
python3 ratios.py
python3 summary.py
python3 figure.py
