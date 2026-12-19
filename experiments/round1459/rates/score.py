import base64,csv,json,sys
from pathlib import Path
import numpy as np
root=Path('../../round1458/transfer')
sys.path.insert(0,str(root))
from transfer_model import predict,peak
def read():
 for p in (root/'results').glob('*/*/*.out'):
  r=json.loads(p.read_text())
  yield (r['h'],r['d'],r['s']),np.frombuffer(base64.b64decode(r['data'],validate=True),dtype='<f8').reshape(60001,4,2)
def main():
 data=dict(read())
 lines={(float(r['h']),float(r['dt']),float(r['s'])):r for r in csv.DictReader((root/'summary.csv').open()) if r['model']=='line'}
 rows=[]
 t=np.arange(60001)*.5
 u=t[:9601]
 for key in sorted(data.keys()&lines.keys()):
  h,d,s=key
  a=data[key]
  y=predict(a).mean(axis=2)
  b=predict(data[h,d,1.25])[9600].mean(axis=1)
  models=dict(fit=np.outer(t,(u@y[:9601])/(u@u)),endpoint=np.outer(t,y[9600]/4800),reference=np.outer(t,b/(4800*(s/1.25)**2)),full=y)
  n=1+round(2*float(lines[key]['end']))
  assert abs(peak(models['reference'][:n]-a[:n,2:].mean(axis=2))-float(lines[key]['commonAbs']))<1e-10
  group={}
  for name,z in models.items():
   err=z[9601:,:,None]-a[9601:,2:]
   e=err.mean(axis=2)
   group[name]=peak(e)
   rows.append(dict(h=h,dt=d,s=s,model=name,common=peak(e),ordinary=peak(err[:,:,0]),central=peak(err[:,:,1]),ppm=peak(e[2400:]-e[:-2400])*1e6/1200))
  print(*key,*[round(x,6) for x in group.values()])
 print(len(rows)//4,'of 24 batches')
 if rows:
  with open('summary.csv','w') as f:
   w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
if __name__=='__main__':main()
