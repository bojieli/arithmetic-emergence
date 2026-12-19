from config import mode
import sys,subprocess,json,time
from pathlib import Path
modes=[(d,m) for d in (-30,-24,24,30) for m in (1,0)]
def run(i):
 cfg=json.loads(Path('predictions.json').read_text())[i//2]
 ref=cfg['ref'];phase=cfg['q'];amp=cfg['amp'];law=i%2
 _,_,ar,ai,ac=mode(1,0,ref)
 _,_,br,bi,bc=mode(2,0,ref)
 args=[280*ref,len(modes),amp,.032,.01,cfg['r'],cfg['i'],br,bi,*ac,*bc]
 for d,m in modes:args.extend((d*5*ref,m,1,0,5,br,bi))
 script='''set -eu
export CUDA_VISIBLE_DEVICES=0
d=$(mktemp -d)
trap 'rm -f "$d/model.cu" "$d/program"; rmdir "$d"' EXIT
cat >"$d/model.cu" <<'CODE'
'''+Path('model.cu').read_text()+f'''
CODE
/usr/local/cuda/bin/nvcc -O3 -arch=native -DRULE=2 -DSIDE={1000*ref} -DMIRROR=0 -DBLEND={law} -DSEXTIC=1 -DREF={ref} -DPULSE={phase} "$d/model.cu" -o "$d/program"
"$d/program"
'''
 dest=Path(f'packet{i}.bin');tmp=dest.with_suffix('.part')
 if dest.exists():return
 start=time.monotonic()
 with tmp.open('wb') as f,dest.with_suffix('.log').open('w') as g:
  subprocess.run(['ssh','-T','cloudml',script],input=(' '.join(map(str,args))+'\n').encode(),stdout=f,stderr=g,check=True)
 assert tmp.stat().st_size==len(modes)*(40*ref+2)*11*8
 tmp.rename(dest);print(i,round(time.monotonic()-start,1),flush=True)
if __name__=='__main__':
 subprocess.run(["shasum","-a","256","-c","frozen.sha256"],check=True)
 subprocess.run(['shasum','-a','256','-c','prospective.sha256'],check=True)
 for i in list(map(int,sys.argv[1:])) or range(8):run(i)
