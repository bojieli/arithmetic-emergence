set -eu
for mode in rest kick;do
 for a in .005 -.005;do python3 -u long.py weak_uniform "$mode" "$a" 1.5 .05 5200;done
done
