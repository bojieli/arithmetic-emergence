set -eu
for f in protocol forecast code;do shasum -a 256 -c "$f.sha256";done
d=$1
r=$2
key=$d-$r
n=$((d*r*10))
args=$(python3 - "$d/$r" <<'PY'
import sys,json
labels=json.load(open('forecast.json'))[sys.argv[1]]['selected']
for amp,nl in ((.01,0),(.01,1),(-.01,1),(.1,1),(-.1,1)):
 for k in labels:print(k,amp,nl)
PY
)
limit=$(python3 -c 'import time,datetime;print(int(datetime.datetime(2026,12,14,6,24,tzinfo=datetime.timezone.utc).timestamp()-time.time()))')
test "$limit" -gt 60
ssh cloudml2 "export CUDA_VISIBLE_DEVICES=$GPU;set -eu;cd /tmp/arith306/beam;d=\$(mktemp -d ./r308XXXXXX);trap 'rm -f \$d/model.cu \$d/g;rmdir \$d' EXIT;cat >\$d/model.cu;/usr/local/cuda/bin/nvcc -DSIDE=$n -DREF=$1 -arch=sm_90 -O3 \$d/model.cu -o \$d/g;echo '$args'|timeout $limit \$d/g" <model.cu >"$key.part" 2>"$key.log"
mv "$key.part" "$key.dat"
