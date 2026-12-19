from config import mode
import sys,subprocess,json,time
from pathlib import Path
def run(i):
 cfg=json.loads(Path('inputs.json').read_text())[i//2]
 phase=cfg['q'];amp=cfg['amp'];law=i%2
 _,_,ar,ai,ac=mode(1,0,1)
 _,_,br,bi,bc=mode(2,0,1)
 distances=cfg.get('d',[-36,-30,-24,24,30,36])
 args=[cfg.get('T',280),len(distances),amp,cfg.get('width',12),phase,.01,cfg['r'],cfg['i'],br,bi,*ac,*bc,*[d*5 for d in distances]]
 script='''set -eu
export CUDA_VISIBLE_DEVICES=0
d=$(mktemp -d)
trap 'rm -f "$d/predict.cu" "$d/program"; rmdir "$d"' EXIT
cat >"$d/predict.cu" <<'CODE'
'''+Path('predict.cu').read_text()+f'''
CODE
/usr/local/cuda/bin/nvcc -O3 -arch=native -DBLEND={law} -DTILES={cfg['tiles']} -DSIDE={cfg['side']} "$d/predict.cu" -o "$d/program"
"$d/program"
'''
 dest=Path(f'forecast{i}.bin');tmp=dest.with_suffix('.part')
 if dest.exists():return
 start=time.monotonic()
 with tmp.open('wb') as f,dest.with_suffix('.log').open('w') as g:
  subprocess.run(['ssh','-T','cloudml',script],input=(' '.join(map(str,args))+'\n').encode(),stdout=f,stderr=g,check=True)
 assert tmp.stat().st_size==len(distances)*42*7*8*4
 tmp.rename(dest);print(i,round(time.monotonic()-start,1),flush=True)
if __name__=='__main__':
 subprocess.run(['shasum','-a','256','-c','prospective.sha256'],check=True)
 for i in list(map(int,sys.argv[1:])) or range(2*len(json.loads(Path('inputs.json').read_text()))):run(i)
