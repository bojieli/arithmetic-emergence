import numpy as np,csv
rows=[]
for i in range(4):
 a=list(csv.DictReader(open(f'score{i}.csv')))
 assert len(a)==288
 rows+=a
def write(name,r):
 with open(name,'w') as fp:
    w=csv.DictWriter(fp,fieldnames=r[0]);w.writeheader();w.writerows(r)
def key(r):return float(r['noise']),int(r['step']),int(r['channels']),int(r['train'])
primary=[r for r in rows if key(r)==(1e-7,1,125,256)]
assert len(primary)==192
write('scores.csv',primary);write('controls.csv',rows)
def stats(rr):
 return np.array([np.mean([float(r[k]) for r in rr]) for k in ['order','speed','graph','classok','recall','nrmse','pass']])
print('noise step channels train law order speed graph classok recall nrmse pass')
for config in sorted(set(key(r) for r in rows)):
 for law in ['native','linear','cyclic','random']:
    sub=[r for r in rows if key(r)==config and r['law']==law]
    assert sorted(int(r['id'])for r in sub)==list(range(48))
    print(*config,law,*stats(sub).round(7))
print('native primary by family')
for f in sorted(set(r['family'] for r in primary)):
 sub=[r for r in primary if r['law']=='native' and r['family']==f]
 print(f,*stats(sub).round(7))
