set -eu
for a in .005 -.005;do python3 -u long.py "$1" "$2" "$a" 1.5 .025 3000;done
