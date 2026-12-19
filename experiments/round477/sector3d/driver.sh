set -eu
export CUDA_VISIBLE_DEVICES="$1" PYTHONPATH=/tmp/r410/py R410PY=/tmp/r410/py
test "$(nvidia-smi -i "$1" --query-gpu=memory.free --format=csv,noheader,nounits)" -gt 95000
trial(){
 out=runs/$1
 test ! -e "$out.args.json"
 python3 native.py --out "$out" --N "${8:-192}" --NY "$4" --dx 2 --dt "$6" --ic "native:native_$2_$3.npz" --noise .00001 --ynoise "$5" --rule orig --pin 1 --T "$7" --light 10 --full 100 >"$out.out" 2>&1
 tail -1 "$out.out"
}
case "$1" in
0) w=0.394591845;;
3) w=0.407;;
4) w=0.412;;
5) w=0.394591845
 trial symmetric $w 4 5 0 .2 20000
 trial single $w 1 5 -1 .2 20000
 trial weaker $w 4 5 .000001 .2 30000
 trial bigger $w 4 5 -1 .2 30000 256
 exit;;
7) for w in 0.394591845 0.407 0.412 0.414; do trial small$w $w 4 1 -1 .2 20000; done
 for w in 0.394591845 0.407 0.412 0.414; do trial wide$w $w 4 1 -1 .2 30000 320; done
 exit;;
*) exit 1;;
esac
trial full$w $w 4 5 -1 .2 20000
trial half$w $w 4 5 -1 .1 20000
trial wideY$w $w 4 5 -1 .2 30000 256
