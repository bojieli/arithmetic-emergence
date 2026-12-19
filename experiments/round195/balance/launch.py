from config import mode
import sys,subprocess,json,time,struct,math
from pathlib import Path
distances=(20,24,28,32)
families=[(i,g,4,1) for g in (.032,.128,.256,.512) for i in (2,3)]
def run(idx,forecast):
 i,gamma,nphase,harm=families[idx]
 cfg=json.loads(Path('predictions.json').read_text())[0 if i<2 else 2]
 phase=cfg['q'];amp=cfg['amp'];law=i%2
 _,_,_,_,ac=mode(1,0,1)
 _,_,br,bi,bc=mode(harm,0,1)
 if forecast:
  args=[280,len(distances),amp,phase,.01,cfg['r'],cfg['i'],br,bi,*ac]
 else:
  args=[280,len(distances),nphase,harm,amp,gamma,.01,cfg['r'],cfg['i'],br,bi,*ac,*bc]
 args.extend([5*d for d in distances])
 script='''set -eu
export CUDA_VISIBLE_DEVICES=0
d=$(mktemp -d)
trap 'rm -f "$d/model.cu" "$d/program"; rmdir "$d"' EXIT
cat >"$d/model.cu" <<'CODE'
'''+Path('predict.cu' if forecast else 'model.cu').read_text()+f'''
CODE
/usr/local/cuda/bin/nvcc -O3 -arch=native -DRULE=2 -DSIDE=600 -DMIRROR=0 -DBLEND={law} -DSEXTIC=1 -DREF=1 -DPULSE={phase} "$d/model.cu" -o "$d/program"
"$d/program"
'''
 dest=Path(('forecast' if forecast else 'packet')+f'{idx}.bin');tmp=dest.with_suffix('.part')
 if dest.exists():return
 start=time.monotonic()
 with tmp.open('wb') as f,dest.with_suffix('.log').open('w') as g:
  subprocess.run(['ssh','-T','cloudml',script],input=(' '.join(map(str,args))+'\n').encode(),stdout=f,stderr=g,check=True)
 assert tmp.stat().st_size==len(distances)*12*8
 tmp.rename(dest);print(idx,round(time.monotonic()-start,1),flush=True)
if __name__=='__main__':
 subprocess.run(['shasum','-a','256','-c','prospective.sha256'],check=True)
 for i in list(map(int,sys.argv[1:])) or range(len(families)):run(i,False)
