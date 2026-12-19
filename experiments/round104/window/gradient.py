"""Exploratory R102 local gradient diagnostic at each correct declaration."""
from run import *
from statistics import fmean
scale=4*pi*1.01*400/.4
def study(d):
 trials=json.loads(Path(f'{d}-400.json').read_text())['trials']
 extra=json.loads(Path(f'{d}-precision.json').read_text())['trials']
 errors={32:[],34:[],36:[],40:[]}
 with open(f'{d}-400.bin','rb') as f:
  for i,r in enumerate(trials):
   u=samples(f.read(112*502*8))
   assert r['first_bad_after_B'] is None
   for row in [r]+extra[3*i:3*i+3]:
    if not row['active'] or row['code']!=r['a']*r['b']%5:continue
    t=row['lag']+r['phase']+9
    assert t>=7
    e=abs(scale*fmean(u[502*k+500]-u[502*k+501] for k in range(t-7,t+1))-1)
    errors[row.get('bits',32)].append(e)
 out={}
 for bits,values in errors.items():
  margin=scale*(2**(8-bits)+1e-10)
  out[bits]=dict(count=len(values),raw_max=max(values,default=None),margin=margin,
      within=sum(v+margin<.02 for v in values))
 Path(f'{d}-gradient.json').write_text(json.dumps(out,indent=1))
 print(d,out)
if __name__=='__main__':
 for d in map(int,sys.argv[1:] or [10,20,40]):study(d)
