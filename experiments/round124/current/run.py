from pathlib import Path
import subprocess as sp,math,tempfile,json
cases=[(a,p,.001)for a in (.02,.08,.2)for p in (0,.1,-.1,.4,-.4)]+[(.08,.1,.0001)]
with tempfile.TemporaryDirectory() as t:
 def exe(name,data):
  sp.run(['c++','-std=c++17','-O3',name+'.cpp','-o',t+'/run'],check=True)
  return sp.check_output([t+'/run'],input=data,text=True).splitlines()
 raw=iter(exe('current',''.join('%g %g %g\n'%c for c in cases)))
 rows=[]
 for a,p,g in cases:
  def parse():return list(map(float,next(raw).split()))
  first=parse()
  n,j,e,m,v=last=parse() if first[0]==128 else first
  rate=.04*g*.998*.35355*4*.20*abs(j)-2e-15
  bound=2*(1+math.floor(math.sqrt(1.002**2/(.998*rate)))) if rate>0 else None
  assert (bound is None or n<=bound) and v>1 and e<1e-11
  rows.append([a,p,g,first,last,bound])
  print(a,p,g,n,bound,e,m)
 Path('results.json').write_text(json.dumps(rows))
