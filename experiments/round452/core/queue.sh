set -eu
export CUDA_VISIBLE_DEVICES=0 PYTHONPATH=/public-tools/r410/py R410PY=/public-tools/r410/py
run_core() {
 name=$1; shift
 test ! -e runs/$name.args.json || exit 2
 python3 core.py --out runs/$name --dx 2 --T 20000 --pin 1 "$@" >runs/$name.out 2>&1
 tail -1 runs/$name.out
}
run_core j44 --N 256 --rule orig --ic ball:sol1.2.npz
run_core j38 --N 256 --rule orig --ic ball:sol1.0.npz
run_core rev44 --N 256 --rule rev --ic ball:sol1.2.npz
run_core half44 --N 256 --rule orig --ic ball:sol1.2.npz --dt 0.2
run_core clean44 --N 256 --rule orig --ic ball:sol1.2.npz --noise 0
run_core wide44 --N 384 --rule orig --ic ball:sol1.2.npz --noise 0
