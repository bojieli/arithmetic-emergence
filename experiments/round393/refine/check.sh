set -eu
cd "$(dirname "$0")"
for r in 1 2;do
 d=$(cat host$r)
 ssh cloudml2 "cd $d; mkdir -p physical$r; for f in h*.json;do if test -s \$f;then ln -sf ../\$f ../\${f%.json}.dat physical$r/;fi;done;OPENBLAS_NUM_THREADS=1 python3 - physical$r" <physical.py >summary$r.txt
done
