set -eu
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=16
python3 validate.py >validation.txt
for t in 8 9; do ./solve 600 25 4.5 "$t" main.p late$t.bin; done
sed 's/for line in Path.*/for line in ["run_case 600 25 1 0 4.5 "+str(i)+" late"+str(i) for i in [8,9]]:/' score.py >late.py
python3 late.py >late.txt
