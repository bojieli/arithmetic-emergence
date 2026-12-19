from pathlib import Path
import math,json
h=.19671567867310397
def response(g,n):
 A=84.7944954564049
 p=q=A;r=s=-A
 for t in range(n):
  j=g*(1 if t>=32 else .5-.5*math.cos(math.pi*t/32))
  c=7.5*(s-q)
  p,q,r,s=q,2*q-p+h*h*(q*(.2*math.log(abs(q))-1)+c+j),s,2*s-r+h*h*(s*(.2*math.log(abs(s))-1)-c+j)
  if t%16==15:yield (q+s)*.5
out=[]
for row in json.loads(Path('results.json').read_text()):
 N,a=row['N'],row['q'];g=float(a)/(.2*N)**3
 z={}
 for line in Path(f'{N}-{a}.log').read_text().splitlines():
  if line.startswith('mean '):
   _,k,s,t,v=line.split()
   z[float(s),int(t)]=float(v)
 full=[(z[float(a),t]-z[-float(a),t])/2 for t in range(16,max(t for _,t in z)+1,16)]
 r=list(response(g,len(full)*16))
 def norm(n):return math.sqrt(sum((x-y)**2 for x,y in zip(r[:n],full[:n]))/sum(x*x for x in full[:n]))
 e=norm(len(full));f=norm(row['actual'][1]//16)
 print(N,a,e,f)
 out.append(dict(N=N,a=a,relative=e,early=f))
Path('homogeneous.json').write_text(json.dumps(out,indent=1))
