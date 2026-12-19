from pathlib import Path
import json,sys,time,subprocess
design=json.loads(Path('design.json').read_text())
def run(i):
 c=design['cases'][i];p=design['params']
 args=[c['k'],c['omega'],p['detector'],p['alpha'],p['beta'],p['W'],p['mu1'],p['mu2'],c['carrier'],*p['nu'],*p['emission'][0],*p['emission'][1]]
 script='''set -eu
export CUDA_VISIBLE_DEVICES=0
d=$(mktemp -d)
trap 'rm -f "$d/model.cu" "$d/program"; rmdir "$d"' EXIT
cat >"$d/model.cu" <<'CODE'
'''+Path('model.cu').read_text()+f'''
CODE
/usr/local/cuda/bin/nvcc -O3 -arch=native -DLENGTH={c['side']} -DDENS={c['scale']} -DSUB={c['sub']} -DSTRETCH={c['dilation']} "$d/model.cu" -o "$d/program"
"$d/program"
'''
 dest=Path(f'coefficient{i}.bin');tmp=dest.with_suffix('.part')
 if dest.exists():return
 start=time.monotonic()
 with tmp.open('wb') as f,dest.with_suffix('.log').open('w') as g:
  subprocess.run(['ssh','-T','cloudml',script],input=(' '.join(map(str,args))+'\n').encode(),stdout=f,stderr=g,check=True)
 assert tmp.stat().st_size==(8*c['dilation']*c['sub']+1)*48*8
 tmp.rename(dest);print(i,round(time.monotonic()-start,1),flush=True)
if __name__=='__main__':
 subprocess.run(['shasum','-a','256','-c','prospective.sha256'],check=True)
 for i in list(map(int,sys.argv[1:])) or range(len(design['cases'])):run(i)
