set -eu
export CUDA_VISIBLE_DEVICES=5 PYTHONPATH=/public-tools/r410/py R410PY=/public-tools/r410/py
while ps -p 118284 -o args= |grep -q r440_ny5_orig; do sleep 15; done
grep -q 't 20000.0 E' /public-tools/r410/runs/r440_ny5_orig.out
test "$(nvidia-smi -i 5 --query-gpu=memory.free --format=csv,noheader,nounits)" -gt 100000
run_sector() {
 name=$1; shift
 test ! -e runs/$name.args.json || exit 2
 python3 core.py --out runs/$name --N 192 --dx 2 --T 20000 --pin 1 --rule orig "$@" >runs/$name.out 2>&1
 tail -1 runs/$name.out
}
run_sector y1j38 --NY 1 --ic ball:sol1.0.npz
run_sector y1j44 --NY 1 --ic ball:sol1.2.npz
run_sector y5j44 --NY 5 --ic ball:sol1.2.npz
run_sector y5j44sym --NY 5 --ic ball:sol1.2.npz --ynoise 0
