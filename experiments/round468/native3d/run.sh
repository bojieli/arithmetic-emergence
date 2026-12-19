set -eu
export CUDA_VISIBLE_DEVICES=5 PYTHONPATH=/public-tools/r410/py R410PY=/public-tools/r410/py
pair() {
 for h in 4 1; do
   out=runs/${1}_$h
   test ! -e "$out.args.json"
   python3 native.py --out "$out" --N "$2" --dx "$3" --dt "$4" --ic "native:native_0.394591845_$h.npz" --noise "$5" --rule orig --pin 1 --T 1200 --light 4 --full 20 >"$out.out" 2>&1
   tail -1 "$out.out"
 done
}
pair base 128 2 .2 0
pair step 128 2 .1 0
pair noise 128 2 .1 .0001
pair fine 256 1 .1 0
pair wide 256 2 .1 0
