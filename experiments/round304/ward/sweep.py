from experiment import *
from statistics import median
def sweep():
 with open("rows.txt","w")as out:
  print('n geometry charge signs pol center min_den verification recoil plus_matter plus_tensor full omit_sideband Bianchi',file=out)
  for n in resolutions:
   for i,vs in enumerate(geometries):
    for r in range(3):
     for pol in (-1,0,1):
      for signs in product((1,-1),repeat=4 if pol<0 else 3):
       gap,err,rows=run(n,r,vs,signs,pol)
       assert gap>1e-8 and err<1e-8
       for row in rows:
        print(n,i,r,''.join('+'if v>0 else '-' for v in signs),pol,row[0],*['%.10g'%x for x in (gap,err,*row[1:])],file=out)
def summary():
 with open('rows.txt')as f:
  labels=next(f).split();data=[dict(zip(labels,l.split()))for l in f]
 print('n type center count min_den max_variation_identity max_recoil max_plus_matter max_plus_tensor max_omit_sideband median_full max_full max_Bianchi')
 for n in resolutions:
  for type in ['TT','pair']:
   for center in [0,1,2]:
    z=[u for u in data if int(u['n'])==n and (int(u['pol'])<0)==(type=='pair')and int(u['center'])==center]
    if not z:continue
    def col(k):return [float(u[k])for u in z]
    print(n,type,center,len(z),*['%.6g'%x for x in [min(col('min_den')),*[max(col(k))for k in ('verification','recoil','plus_matter','plus_tensor','omit_sideband')],median(col('full')),max(col('full')),max(col('Bianchi'))]])
    if n==0:assert max(col('full'))<1e-8
if __name__=='__main__':sweep();summary()
