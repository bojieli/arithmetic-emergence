set -eu
export CUDA_VISIBLE_DEVICES=7 PYTHONPATH=/public-tools/r410/py R410PY=/public-tools/r410/py
while ps -p 121121,121124 -o args= |grep -q 'runs/r441_w'; do sleep 10; done
for w in 0.388200 0.391000; do grep -q 't 20000.0 E' ../r410/runs/r441_w$w.out; done
test "$(nvidia-smi -i 7 --query-gpu=memory.free --format=csv,noheader,nounits)" -gt 95000
one() {
 out=runs/$1_$2_$3
 test ! -e "$out.args.json"
 python3 periodic.py --out "$out" --exterior "$2" --N "$4" --dx "$5" --dt "$6" --ic "native:native_0.394591845_$3.npz" --noise 0 --rule orig --pin 1 --T "${7:-1200}" --light 4 --full 20 >"$out.out" 2>&1
 tail -1 "$out.out"
}
for h in 4 1; do
 one step center $h 128 2 .1
 one step mean $h 128 2 .1
 one base center $h 128 2 .2
done
one step cut 4 128 2 .1
one fine center 4 256 1 .1
one wide center 4 256 2 .1
one long center 4 192 2 .1 20000
