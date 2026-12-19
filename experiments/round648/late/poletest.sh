export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
for job in "3 1 0 180" "4 1 0 180" "3 1 2 320" "3 1 1 180";do
 ../../round408/clocks/.venv/bin/python -u pole.py $job > "pole${job// /_}.txt" &
done
wait
