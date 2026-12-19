set -eu
cd /public-tools/r488
export CUDA_VISIBLE_DEVICES="$1" PYTHONPATH=$PWD/py R410PY=$PWD/py
idx=$(($1+$2))
case $((idx%4)) in
0) w=0.38798;;
1) w=0.3894;;
2) w=0.394591845;;
3) w=0.407;;
esac
case $((idx/4)) in
0) mode=1; dt=.2; tag=main;;
1) mode=2; dt=.2; tag=control;;
2) mode=1; dt=.1; tag=step;;
esac
test "$(nvidia-smi -i "$1" --query-gpu=memory.free --format=csv,noheader,nounits)" -gt 100000
evolve() {
 out=runs/${tag}_${w}_$1
 test ! -e "$out.args.json"
 python3 clock.py --out "$out" --exterior center --N "$2" --NY 5 --dx "$3" --dt "$dt" --ic "native:native_${w}_4.npz" --noise 0 --rule orig --pin 1 --T "$5" --light 50 --full 100 --perturb "$4" --ymode "$mode" >"$out.out" 2>&1
 grep -q '^done' "$out.out"
 tail -1 "$out.out"
}
evolve initial 96 2 .001 30000
evolve halfseed 96 2 .0005 30000
evolve wide 160 2 .001 30000
evolve fine 192 1 .001 20000
