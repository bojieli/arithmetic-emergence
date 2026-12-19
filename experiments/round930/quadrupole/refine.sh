set -eu
for h in 1 .5;do
 for a in -10 24 48 80;do MASK=$a ../../round408/clocks/.venv/bin/python run.py $h .0625 200 mixed & done
 wait
done
