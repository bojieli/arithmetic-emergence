from score import *
def margin(y,q,angle):
 z=y*q.conjugate()/abs(q)
 return min(abs(y)-.0002,z.real*math.sin(angle)-abs(z.imag)*math.cos(angle))
def main():
 rows=[]
 for p in json.loads(Path('predictions.json').read_text()):
  if not Path("late%d_%d_%d.txt"%(p['s'],p['d'],p['age'])).exists():continue
  ctr,pilot,data=raw(p)
  mainref=[complex(*z) for z in p['curves']['projected']][480:]
  assist=signal(pilot[-121:],6)
  assert min(map(abs,mainref+assist))>=.0004
  for (R,k),x in sorted(data.items()):
   tag=[y*cmath.exp(-1j*k*math.pi/4) for y in signal(x[-121:],6)]
   margins={}
   for key,ref in [('projected',mainref),('pilot',assist)]:
    for n in [2,8]:
     if n==2 and k not in (0,4) or n==8 and R==6:continue
     m=min(margin(y,q,math.pi/n) for y,q in zip(tag,ref))
     margins[key+str(n)]=m
   rows.append(dict(s=p['s'],d=p['d'],age=p['age'],k=k,R=R,margins=margins))
 for r in [6,8]:
  for key in ['projected2','pilot2','projected8','pilot8']:
   v=[q['margins'][key] for q in rows if q['R']==r and key in q['margins']]
   if v:print(r,key,len(v),sum(t>0 for t in v),min(v),min((t for t in v if t>0),default=None))
 name='robustness.json' if len(rows)==180 else 'partial_robustness.json'
 Path(name).write_text(json.dumps(rows,indent=2,allow_nan=False)+'\n')
if __name__=='__main__':main()
