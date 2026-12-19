from config import mode
import sys,subprocess,json,time
from pathlib import Path
strengths=(.032,)
def run(idx):
 i=idx%8; gamma=strengths[idx//8]
 cfg=json.loads(Path('predictions.json').read_text())[i//2]
 phase=cfg['q'];amp=cfg['amp'];law=i%2
 _,_,ar,ai,ac=mode(1,0,1)
 _,_,br,bi,bc=mode(2,0,1)
 modes=[(d,m) for d in json.loads(Path('frozen.json').read_text())[i]['selected'] for m in (1,0)]
 args=[cfg['T'],len(modes),amp,gamma,.01,cfg['r'],cfg['i'],br,bi,*ac,*bc]
 for d,m in modes:args.extend((d,m,1,0,5,br,bi))
 script='''set -eu
export CUDA_VISIBLE_DEVICES=0
d=$(mktemp -d)
trap 'rm -f "$d/model.cu" "$d/program"; rmdir "$d"' EXIT
cat >"$d/model.cu" <<'CODE'
'''+Path('model.cu').read_text()+f'''
CODE
/usr/local/cuda/bin/nvcc -O3 -arch=native -DRULE=2 -DSIDE=600 -DMIRROR=0 -DBLEND={law} -DSEXTIC=1 -DREF=1 -DPULSE={phase} -DSW={cfg['width']} "$d/model.cu" -o "$d/program"
"$d/program"
'''
 dest=Path(f'packet{idx}.bin');tmp=dest.with_suffix('.part')
 if dest.exists():return
 start=time.monotonic()
 with tmp.open('wb') as f,dest.with_suffix('.log').open('w') as g:
  subprocess.run(['ssh','-T','cloudml',script],input=(' '.join(map(str,args))+'\n').encode(),stdout=f,stderr=g,check=True)
 assert tmp.stat().st_size==len(modes)*42*11*8
 tmp.rename(dest);print(idx,round(time.monotonic()-start,1),flush=True)
if __name__=='__main__':
 for name in ('prospective.sha256','frozen.sha256'):
  subprocess.run(['shasum','-a','256','-c',name],check=True)
 for i in list(map(int,sys.argv[1:])) or range(4):run(i)
