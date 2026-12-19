import json,math
from pathlib import Path
def read(folder):
 a=json.load(open('../../round'+folder+'/results.json'))['cases'].values()
 return {(r['high'],r['width']):r for r in a}
old=read('152/equalenergy')
out=[]
for path in ['153/branchenergy','154/charges']:
 new=read(path)
 assert new.keys()==old.keys()
 for key,r in old.items():
  a=new[key]['a']/r['a']
  for dist,y in r['results'].items():
   z=new[key]['results'][dist]
   for field in ['dv','dx','gradient']:
    val=lambda t:t['active'][field]-t['free'][field]
    ratio=val(z)/val(y)
    out.append([path,*key,dist,field,a,ratio,*[abs(a**p/ratio-1)for p in (1,2,3)]])
json.dump(out,open('results.json','w'))
for field in ['dv','dx','gradient']:
 for band in [0,1]:
  for cutoff in [0,.1]:
   r=[t for t in out if t[1]==band and t[4]==field and abs(t[5]-1)>=cutoff]
   if r:print(field,band,cutoff,len(r),*[max(t[i]for t in r)for i in [7,8,9]],min(t[5]for t in r),max(t[5]for t in r))
