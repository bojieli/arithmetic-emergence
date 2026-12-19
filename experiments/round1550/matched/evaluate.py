from matched import *
import csv,statistics
root=Path('../../round1549/rates')
def index(path):return {(int(r['seed']),float(r['eps']),int(r['rep'])):r for r in csv.DictReader(open(path))}
ref=index(root/'summary.csv');inputs=index('../../round1548/repeats/summary.csv')
rows=[];checks=[]
for f in sorted(Path('../../round1519/repeats/results').glob('*/*/*.out')):
 rep=int(f.parent.parent.name);seed=int(f.stem.split('_')[-1])
 obs=np.fromfile(f,dtype='<f8').reshape(2,56385,2)
 site=decode(Path('../../round1476/detector/results/1434')/f.parent.name/f.name,3)['site']
 factors=json.loads((root/'results'/str(rep)/f.parent.name/f.name).read_text())
 for i,(e,y,m) in enumerate(zip([.003,.01],obs,factors,strict=True)):
  k=seed,e,rep
  r=ref[k];w=float(inputs[k]['launchWeight'])
  row=dict(seed=seed,eps=e,rep=rep,other=r['other']=='True')
  for tag,v,calc in [('old',y,baseline),('avg',y*m['factor'],baseline),('matched',y*m['factor'],matched)]:
   a=dict(site=site[i*2],observer=v*gains['observer'][:2])
   z=calc(a,2/3,w,True)
   row[tag+'Pass']=bool(row['other'] and (tag=='old' or m['adjusted']<.05) and z[0]<=.05 and z[-1]<=.0005)
   for name,val in zip(['Gap','Late','Individual','Common','Rate'],z):
    row[tag+name]=val
    if tag!='matched':checks.append(abs(val-float(r[tag+name])))
   if tag!='matched':assert row[tag+'Pass']==(r[tag+'Pass']=='True')
  rows.append(row)
assert len(rows)==64 and max(checks)<1e-8
print(len(rows),'observations',len(checks),'checks',max(checks))
with open('summary.csv','w') as f:
 w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
for e in [.003,.01]:
 g=[r for r in rows if r['eps']==e]
 print(e,'passes',*[sum(r[tag+'Pass'] for r in g) for tag in ['old','avg','matched']])
 for field in ['Gap','Individual','Rate']:
  a,b=[[statistics.median(r[tag+field] for r in g if r['seed']==s) for s in range(3301,3309)] for tag in ['old','matched']]
  print(field,sum(y<x for x,y in zip(a,b)),statistics.median(a),statistics.median(b))
 for r in g:
  if r['oldPass']!=r['matchedPass']:print('change',r['seed'],r['rep'],r['oldPass'],r['matchedPass'],r['oldGap'],r['matchedGap'])
