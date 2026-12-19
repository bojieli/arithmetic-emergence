from pathlib import Path
import json,sys,time,subprocess
design=json.loads(Path('design.json').read_text())
from datetime import datetime,timezone
cutoff=int(datetime(2026,12,14,6,24,tzinfo=timezone.utc).timestamp())
def run(i):
 c=design['cases'][i];p=design['params']
 args=[(c['k']-c['k0'])*c['L'],c['w'],c['a'],p['alpha'],p['beta'],p['W'],c['m1'],c['m2'],c['k0'],c['b0'],c['A'],c['ws'],c['wp'],(c['b']-c['b0'])*c['L'],c['offset'],*c['goals'].keys(),*p['nu'],*c['emission'][0],*c['emission'][1]]
 script='''set -eu
export CUDA_VISIBLE_DEVICES=GPU_SLOT
d=$(mktemp -d /tmp/arith306/ramp/task.XXXXXXXX)
trap 'rm -f "$d/model.cu" "$d/program"; rmdir "$d"' EXIT
cat >"$d/model.cu" <<'CODE'
'''+Path('model.cu').read_text()+f'''
CODE
/usr/local/cuda/bin/nvcc -O3 -arch=sm_90 -DLENGTH=150 -DDENS={c['D']} -DSUB={c['sub']} -DSTRETCH={c['L']} "$d/model.cu" -o "$d/program"
left=$(({cutoff}-$(date -u +%s)))
[ "$left" -gt 5 ] && timeout "$left" "$d/program"
'''
 script=script.replace('GPU_SLOT',str(c['family']))
 dest=Path(f'coefficient{i}.bin');tmp=dest.with_suffix('.part')
 if dest.exists():return
 start=time.monotonic()
 with tmp.open('wb') as f,dest.with_suffix('.log').open('w') as g:
  subprocess.run(['ssh','-T','cloudml2',script],input=(' '.join(map(str,args))+'\n').encode(),stdout=f,stderr=g,check=True)
 assert tmp.stat().st_size==(8*c['L']*c['sub']+1)*24*8
 tmp.rename(dest);print(i,round(time.monotonic()-start,1),flush=True)
if __name__=='__main__':
 subprocess.run(['shasum','-a','256','-c','prospective.sha256'],check=True)
 for i in range(int(sys.argv[1]),len(design['cases']),2):
  assert design['cases'][i]['family']==int(sys.argv[1])
  c=design['cases'][i]
  if Path(f'coefficient{i}.bin').exists():continue
  cost=30+1.5*46*(c['D']/4)**3*c['L']*c['sub']/64
  if time.time()+cost>cutoff:
   print('Resource guard at case',i);break
  run(i)
