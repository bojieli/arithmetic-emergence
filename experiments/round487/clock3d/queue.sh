set -eu
export CUDA_VISIBLE_DEVICES=1 PYTHONPATH=/public-tools/r410/py R410PY=/public-tools/r410/py
test "$(nvidia-smi -i 1 --query-gpu=memory.free --format=csv,noheader,nounits)" -gt 110000
run() {
 out=runs/$1
 test ! -e "$out.args.json"
 python3 clock.py --out "$out" --exterior center --N "$2" --NY 5 --dx 2 --dt "$3" --ic native:native_0.394591845_4.npz --noise 0 --rule orig --pin 1 --T 18000 --light 50 --full 100 --perturb "$4" --ymode "$5" >"$out.out" 2>&1
 tail -1 "$out.out"
}
run first 96 .2 .001 1
run half 96 .2 .0005 1
run control 96 .2 .001 2
run step 96 .1 .001 1
run wide 144 .2 .001 1
run large 192 .2 .001 1
