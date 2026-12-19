from config import mode
import sys,subprocess,json,time,struct,math
from pathlib import Path
distances=(-32,-20,20,32)
families=[(i,.032,4,1) for i in range(4)]+[(i,.008,4,1) for i in range(4)]+[(i,.032,4,2) for i in (2,3)]+[(i,0.,4,1) for i in (2,3)]+[(i,.032,8,1) for i in (2,3)]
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
 assert tmp.stat().st_size==len(distances)*(14 if forecast else 10)*8
 tmp.rename(dest);print(idx,round(time.monotonic()-start,1),flush=True)
def predict(r):
 plus,minus,copy,interference=[math.sqrt(r[k]/r[0]) for k in (2,3,1,4)]
 def ratio(i,j):return (r[i+j]-r[i]*r[5+j]/r[5])/r[5]
 return dict(plus=plus,minus=minus,charge=(r[6]+r[7])/r[5],dx=ratio(8,1)+ratio(8,2),dv=ratio(11,1)+ratio(11,2),only_plus=copy,only_minus=0.,only_charge=r[6]/r[5],only_dx=ratio(8,1),only_dv=ratio(11,1),interference=interference,freeQ=r[5])
def coefficients():
 out=[]
 for i in range(4):
  rows=list(struct.iter_unpack('<14d',Path(f'forecast{i}.bin').read_bytes()))
  assert len(rows)==4
  out.append([predict(r) for r in rows])
 return out
if __name__=='__main__':
 forecast=sys.argv[1]=='predict'
 for name in ['prospective.sha256']+([] if forecast else ['frozen.sha256']):
  subprocess.run(['shasum','-a','256','-c',name],check=True)
 for i in list(map(int,sys.argv[2:])) or range(4 if forecast else len(families)):run(i,forecast)
 if forecast:Path('coefficients.json').write_text(json.dumps(coefficients(),indent=2)+'\n')
