import itertools,json
from pathlib import Path
def shift(state,g,n):
 x,y,z=state;a,b=g
 return ((x+a)%n,(y+b)%n,(z+b*(x+a))%n)
def defect(g,h,n):
 s=(0,0,0)
 return (shift(shift(s,g,n),h,n)[2]-shift(shift(s,h,n),g,n)[2])%n
rows=[]
for n in range(2,13):
 count=[0]*3
 for a,b,c,d in itertools.product(range(n),repeat=4):
  g=(a,b);h=(c,d)
  area=a*d-b*c
  delta=defect(g,h,n)
  assert delta==area%n
  if delta:continue
  count[0]+=1
  count[1]+=int(area!=0)
  accessible=all(defect(s,u,n)==0 for s in (g,h) for u in [(1,0),(0,1)])
  assert accessible==(a==b==c==d==0)
  count[2]+=int(accessible)
 # shortest largest squared norm for independent vectors with commuting lifts
 best=n*n;pair=None
 for a,b,c,d in itertools.product(range(-n,n+1),repeat=4):
  norm=max(a*a+b*b,c*c+d*d)
  if norm>best or a*d==b*c:continue
  if defect((a,b),(c,d),n)==0:
   best=norm;pair=[[a,b],[c,d]]
 assert pair and best>=n
 rows.append(dict(n=n,pairs=n**4,commuting=count[0],nonzero_det_representatives=count[1],unit_access=count[2],minimum_max_norm_squared=best,witness=pair))
Path('results.json').write_text(json.dumps(rows,indent=1))
print(sum(a['pairs'] for a in rows),sum(a['commuting'] for a in rows),[a['minimum_max_norm_squared'] for a in rows])
