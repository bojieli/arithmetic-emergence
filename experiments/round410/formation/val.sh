cd /tmp/r410; export PYTHONPATH=/tmp/r410/py CUDA_VISIBLE_DEVICES=5; mkdir -p v
C="--rho0 1e-4 --sigv 0.15 --seed 1 --pin 1 --T 600 --light 10 --full 50 --proj 1000"
python3 form.py --N 64 --NY 1 --ynoise 0 $C --out v/c25 > v/c25.log 2>&1
python3 form.py --N 64 --NY 5 --ynoise 0 $C --out v/c125 > v/c125.log 2>&1
python3 form.py --N 64 --NY 5 --ynoise 1e-3 $C --out v/c125n > v/c125n.log 2>&1
for cfg in "128 2 0.4 dx2dt4" "128 2 0.2 dx2dt2" "128 2 0.1 dx2dt1" "256 1 0.2 dx1dt2" "256 1 0.1 dx1dt1"; do set -- $cfg
python3 form.py --N $1 --dx $2 --dt $3 --rho0 1e-4 --sigv 0.15 --seed 1 --pin 1 --T 1500 --light 10 --full 100 --proj 1000 --out v/cv_$4 > v/cv_$4.log 2>&1
done
