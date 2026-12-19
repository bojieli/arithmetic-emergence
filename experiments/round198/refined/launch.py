from config import mode
import sys,subprocess,json,time
from pathlib import Path
def run(i):
 cfg=json.loads(Path('inputs.json').read_text())[i//2]
 ref=cfg["ref"];N=cfg["N"];D=min(N,560*ref)
 phase=cfg['q'];amp=cfg['amp'];law=i%2
 _,_,ar,ai,ac=mode(1,0,ref)
 _,_,br,bi,bc=mode(2,0,ref)
 distances=[-30,-24,24,30]
 args=[280*ref,len(distances),amp,12*ref,phase,.01,cfg['r'],cfg['i'],br,bi,*ac,*bc,*[d*5*ref for d in distances]]
 script='''set -eu
export CUDA_VISIBLE_DEVICES=0
d=$(mktemp -d)
trap 'rm -f "$d/predict.cu" "$d/program"; rmdir "$d"' EXIT
cat >"$d/predict.cu" <<'CODE'
'''+Path('predict.cu').read_text()+f'''
CODE
/usr/local/cuda/bin/nvcc -O3 -arch=native -DBLEND={law} -DREF={ref} -DSIDE={N} -DDETECT={D} "$d/predict.cu" -o "$d/program"
"$d/program"
'''
 dest=Path(f'forecast{i}.bin');tmp=dest.with_suffix('.part')
 if dest.exists():return
 start=time.monotonic()
 with tmp.open('wb') as f,dest.with_suffix('.log').open('w') as g:
  subprocess.run(['ssh','-T','cloudml',script],input=(' '.join(map(str,args))+'\n').encode(),stdout=f,stderr=g,check=True)
 assert tmp.stat().st_size==len(distances)*(40*ref+2)*7*8
 tmp.rename(dest);print(i,round(time.monotonic()-start,1),flush=True)
if __name__=='__main__':
 subprocess.run(['shasum','-a','256','-c','prospective.sha256'],check=True)
 for i in list(map(int,sys.argv[1:])) or range(2*len(json.loads(Path('inputs.json').read_text()))):run(i)
