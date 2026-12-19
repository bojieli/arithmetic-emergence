from pathlib import Path
import numpy as np,json,csv,statistics
root=Path('../../round1524/shared')
refs={(float(r['h']),float(r['dt']),int(r['seed'])):r for r in csv.DictReader(open(root/'summary.csv')) if r['run']=='1466'}
data={};rows=[]
for f in Path('results/1466').glob('*/*.out'):
 _,h,d,_,_,s=map(float,f.stem.split('_'))
 k=h,d,int(s)
 if k not in refs:continue
 assert k not in data
 data[k]=json.loads(f.read_text()),np.fromfile(root/f,dtype='<f8')
def rms(y):return float(np.sqrt(np.mean(y*y)))
for h,d in sorted({k[:2] for k in data}):
 keys=[(h,d,j) for j in range(3201,3209)]
 if not all(k in data for k in keys):continue
 X,Y=map(np.array,zip(*(data[k] for k in keys)))
 assert X.shape==(8,2) and Y.shape==(8,30001)
 for j,k in enumerate(keys):
  ix=np.arange(8)!=j
  row=dict(h=h,dt=d,seed=k[-1],x0=X[j,0],x1=X[j,1])
  for label,cols in [('ordinary',[0]),('central',[1]),('both',[0,1])]:
   A=X[ix][:,cols];B=Y[ix]
   coef,_,rank,sv=np.linalg.lstsq(A,B,rcond=None)
   assert rank==len(cols) and np.linalg.norm(A.T@(B-A@coef))<1e-9*np.linalg.norm(A.T@B)
   err=X[j,cols]@coef-Y[j]
   row[label]=rms(err)/rms(Y[j])
  ref=refs[k];late=rms(err[15001:])
  row.update(late=late,line=float(ref['line']),two=float(ref['err2']) if ref['err2'] else None,maximum=float(abs(err).max()))
  rows.append(row)
print(len(rows),'of 24 batches',len(data),'inputs')
if rows:
 with open('summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
 for h,d in sorted({(r['h'],r['dt']) for r in rows}):
  g=[r for r in rows if (r['h'],r['dt'])==(h,d)]
  print(h,d,sum(r['both']<.25 for r in g),sum(r['late']<r['line'] for r in g),*[statistics.median(r[k] for r in g if r[k]!=None) for k in ['ordinary','central','both','late','line','two']])
