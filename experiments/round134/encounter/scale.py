from run import *
def extract(f):
 return {(j[6],j[2],j[3]):rows[3] for j,rows in json.load(open(f+'.json')) if j[:2]==[8,1] and j[4]==1 and j[7:]==[40,.15]}
ref=extract('results')
d=extract('gain')
for g in [.01,.1,-.1,.25]:
 active=[(r,ref[.001,a,b])for (h,a,b),r in d.items()if h==g and min(a,b)>=0]
 null=[r for (h,a,b),r in d.items()if h==g and min(a,b)<0]
 for i,k in enumerate(['Z','C'],1):
  z=lambda r:complex(*r[k])
  v=[abs(z(r))for r,_ in active]
  print(g,k,'hits',sum(read(z(r))==r['want']for r,_ in active),'false',sum(read(z(r))!=None for r in null),'range',min(v),max(v),'error',max(abs(z(r)/z(s)*(.001/g)**i-1)for r,s in active),'peak',max(r['peak']for r,_ in active))
