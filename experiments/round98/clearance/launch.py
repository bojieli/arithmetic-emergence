from pathlib import Path
import os,subprocess,json,time,sys
subprocess.run(['shasum','-a','256','-c','test.sha256'],check=True)
script="""set -eu
export CUDA_VISIBLE_DEVICES="""+str(int(os.environ["GPU"]))+"""
d=$(mktemp -d)
trap 'rm -f "$d/matter.cu" "$d/matter"; rmdir "$d"' EXIT
cat >"$d/matter.cu" <<'ENDCODE'
"""+Path('matter.cu').read_text()+"""
ENDCODE
/usr/local/cuda/bin/nvcc -O3 -arch=native -std=c++17 "$d/matter.cu" -o "$d/matter"
"$d/matter"
"""
cases=json.loads(Path('cases.json').read_text())
for i in (list(map(int,sys.argv[1:])) or [0,1,2]):
    f=Path(f'packet{i}.txt')
    if f.exists():continue
    c=cases[i]
    data=' '.join(map(str,[i,c['m'],c['n'],c['steps'],c['r'],c['width'],c['q'],c['amp'],c['speed'],c['frequency'],*c['previous'],*c['cell']]))+'\n'
    start=time.monotonic()
    tmp=f.with_suffix('.part')
    with tmp.open('w') as out:
        subprocess.run(['ssh','-T','cloudml',script],text=True,input=data,check=True,stdout=out)
    tmp.rename(f)
    print(i,round(time.monotonic()-start,1),flush=True)
