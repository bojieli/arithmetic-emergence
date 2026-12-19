set -eu
for caseid in "$@";do
 for stride in 4 1;do
  ../../round408/clocks/.venv/bin/python score.py $caseid $stride
 done
done
