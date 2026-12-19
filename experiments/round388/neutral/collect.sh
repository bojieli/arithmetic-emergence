set -eu
cd "$(dirname "$0")"
src=$(cat ../../round385/evolve/host)
for path in . ../../round389/potential;do
 d=$(cat $path/host)
 ssh cloudml "cd $d; python3 - $src" <score.py >"$path/score.txt"
 ssh cloudml "cd $d;for f in *.dat;do if test \$(wc -l <\$f) -eq 9;then echo \$f;fi;done |tar cf - -T -" |tar xf - -C "$path"
done
