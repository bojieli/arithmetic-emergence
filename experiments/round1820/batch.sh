set -eu
for dir in one.125 one.0625 zero.125 zero.0625;do (cd $dir;sh run.sh;wc -l summary.txt);done
