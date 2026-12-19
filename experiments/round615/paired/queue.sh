set -eu
python3 -u long.py "$1" "$2" 0 1.5 .05 1000
for a in .005 -.005;do python3 -u long.py "$1" "$2" "$a" 1.5 .05 3000;done
