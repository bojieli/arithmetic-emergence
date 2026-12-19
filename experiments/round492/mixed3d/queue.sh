set -eu
cd /public-tools/r492
export CUDA_VISIBLE_DEVICES=7 PYTHONPATH=/public-tools/r410/py R410PY=/public-tools/r410/py
test "$(nvidia-smi -i 7 --query-gpu=memory.free --format=csv,noheader,nounits)" -gt 100000
run(){
 name=runs/$1_$2
 test ! -e "$name.args.json"
 mixed="--mixed m${2}_0.5_500.0_4_0.npz"
 if [ "$1" = pure ]; then mixed=''; fi
 python3 test.py --out "$name" --N "$3" --NY 5 --dt "$4" --dx 2 --ic native:native_${2}_4.npz --pin 1 --rule orig --noise 0 --exterior center --T 18000 --light 50 --full 100 --perturb "$5" --ymode "$6" $mixed ${7:-} >"$name.out" 2>&1
 grep '^done' "$name.out"
}
for w in 0.394591845 0.407; do run even $w 96 .2 .001 1; done
for w in 0.394591845 0.407; do
 run odd $w 96 .2 .001 1 --odd
 run pure $w 96 .2 .001 1
 run zero $w 96 .2 0 1
 run y2 $w 96 .2 .001 2
 run smallstep $w 96 .1 .001 1
 run wide $w 160 .2 .001 1
done
