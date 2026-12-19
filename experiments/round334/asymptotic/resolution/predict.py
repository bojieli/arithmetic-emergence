from pathlib import Path
import math,kernel,json,tempfile,subprocess
p=json.loads(Path('axial.json').read_text())['params']
with tempfile.TemporaryDirectory() as td:
 cmd=td+'/test'
 subprocess.run(['c++','-O3','-std=c++17','kernel.cpp','-o',cmd],check=True)
 obs={}
 for n in [128,160]:
  args=[n,4096,*[math.sqrt(p['alpha']*v) for v in [p['W'],*p['nu'][1:]]]]
  val=subprocess.check_output([cmd],input=' '.join(map(str,args))+'\n',text=True)
  for line in val.splitlines():
   a=line.split();k=tuple(map(int,a[:5]))
   obs.setdefault(k,{})[n]=list(map(float,a[5:]))
rows=[]
for (f,l,L,j,d),v in obs.items():
 B,J,Q,F=v[160]
 near=((18,28) if f else (24,30))[int(d==60)] if d>=54 else d
 speed=[1.0625,1.,0][j if j<2 else 2] if j<2 else 0.
 w,u=(10,6) if f else (12,5)
 def local(t):
  r=math.hypot(near,2*speed*t)
  return near/r*kernel.derivative(r,w,u,16)
 k=2*kernel.integral(local,0.,4.,16)
 rows.append(dict(f=f,l=l,L=L,j=j,d=d,B=B,J=J,Q=Q,F=F,close=k,quad=max(abs((x-y)/k) for x,y in zip(v[128][1:],v[160][1:]))))
Path('predictions.json').write_text(json.dumps(rows,indent=2)+'\n')
