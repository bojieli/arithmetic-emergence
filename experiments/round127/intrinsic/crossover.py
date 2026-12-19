from run import *
data=json.loads(Path('results.json').read_text())
out=[]
for d in [1,2,4,8,16,32,64,128,256]:
 low=.001;high=.1
 def eq(phi):
  _,a,b=rates(1,d,phi);return a-b
 assert eq(low)<0 and eq(high)>0
 for _ in range(50):
  m=(low+high)/2
  if eq(m)>0:high=m
  else:low=m
 for x in data:
  if x['mesh']!=.005 or x['d']!=d:continue
  if x['peak_normalized']<m:
   radius=None
  else:
   p=solve(x['N'],.005)
   a,b=0,100
   for _ in range(45):
    radius=.5*(a+b)
    if x['peak_normalized']*sample(p,radius)/p['phi']>m:a=radius
    else:b=radius
  out.append(dict(d=d,threshold=m,r=x['source'],N=x['N0'],law=x['law'],radius=radius))
  if x['source']==1 and x['N0']==1 and x['law']=='fixed_N':print(d,m,radius)
Path('crossover.json').write_text(json.dumps(out,indent=1))
