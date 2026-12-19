set -eu
cd "$(dirname "$0")"
mkdir -p data
for r in 1 2; do
 d=$(cat ../../round382/threshold/host$r)
 ssh cloudml2 "cd $d && for f in r*.json;do printf '%s\n' \$f \${f%.json}.dat;done |tar czf - -T -" |tar xzf - -C data
 d=$(cat ../../round379/relax/host$r)
 s=$(cat ../../round381/project/host$r)
 ssh cloudml "tar czf - -C $d t${r}_12_250_0_0.dat t${r}_12_250_0_0.json -C $s r${r}_c10_a12_rest.dat r${r}_c10_a12_rest.json" |tar xzf - -C data
done
