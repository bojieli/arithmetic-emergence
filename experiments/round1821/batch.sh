set -eu
for d in 0.9_.125 1.1_.125 0.9_.0625 1.1_.0625;do (cd "$d";sh run.sh;echo "$d done");done
