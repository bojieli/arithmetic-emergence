from pathlib import Path
import sys,subprocess,time,json
from design import modes,mode
subprocess.run(['shasum','-a','256','-c','prospective.sha256'],check=True)
data=json.loads(Path('predictions.json').read_text())
def run(i):
 c=data[i]; high=c['high'];a=c['amp'];width=c['width']
 _,_,ar,ai,ac=mode(1,high,1)
 _,_,br,bi,bc=mode(2,0,1)
 args=[280,len(modes),a,.032,.01,ar,ai,br,bi,*ac,*bc]
 for d,m in modes:args.extend((d*5,m,1,0,5,br,bi))
 script='''set -eu
export CUDA_VISIBLE_DEVICES=0
d=$(mktemp -d)
trap 'rm -f "$d/model.cu" "$d/program"; rmdir "$d"' EXIT
cat >"$d/model.cu" <<'CODE'
'''+Path('model.cu').read_text()+f'''
CODE
/usr/local/cuda/bin/nvcc -O3 -arch=native -DRULE=2 -DSIDE=600 -DMIRROR=1 -DBLEND=1 -DSEXTIC=1 -DREF=1 -DSR={-1 if high else 1} -DSW={width} "$d/model.cu" -o "$d/program"
"$d/program"
'''
 dest=Path(f'packet{i}.bin');tmp=dest.with_suffix('.part')
 if dest.exists():return
 start=time.monotonic()
 with tmp.open('wb') as f,dest.with_suffix('.log').open('w') as g:
  subprocess.run(['ssh','-T','cloudml',script],input=(' '.join(map(str,args))+'\n').encode(),stdout=f,stderr=g,check=True)
 assert tmp.stat().st_size==len(modes)*42*11*8
 tmp.rename(dest);print(i,round(time.monotonic()-start,1),flush=True)
for i in list(map(int,sys.argv[1:])) or [0,6,1,4,2,3,5,7]:run(i)
