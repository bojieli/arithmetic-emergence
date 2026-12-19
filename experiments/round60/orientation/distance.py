"""Exact relative distance to wrong-angle sector in complex detector space.
Independently construct adversarial perturbations on either side of each nearest boundary.
"""
from run import *
def assess(axis):
 rows=[]
 with Path(f'{axis}-300.bin').open('rb') as stream:
  while header:=stream.readline():
   h=list(map(float,header.split()))
   blank,a,b,t=map(int,h[2:6]);buf=stream.read(51*51*16)
   if blank:continue
   unit=cmath.exp(-1j*math.tau*a*b/5)
   v=[complex(x,y)*unit for x,y in struct.iter_unpack('<dd',buf) if x or y]
   q=sum(w*w for w in v);E=sum(abs(w)**2 for w in v)
   S=math.sin(math.pi/5);C=math.cos(math.pi/5)*(-1 if q.imag>=0 else 1)
   f=S*q.real+C*q.imag
   if f<=0:
    rows.append(dict(axis=axis,a=a,b=b,time=t//5,relative=0,certified=0))
    continue
   u=(S+1j*C)
   # M w = (S+iC) conjugate(w), hence the orthogonal projections are (I±M)/2.
   P=math.sqrt((E+f)/2);N=math.sqrt((E-f)/2)
   assert N>0
   def projection(w):
    y=u*w.conjugate()
    return .25*(P+N)*((w+y)/P+(w-y)/N)
   z=[projection(w)-w for w in v]
   radius=(P-N)/math.sqrt(2*E)
   assert abs(math.sqrt(sum(abs(w)**2 for w in z)/E)-radius)<1e-10
   boundary=[]
   for scale in (1-1e-5,1.,1+1e-5):
    test=sum((x+scale*y)**2 for x,y in zip(v,z))
    boundary.append((S*test.real+C*test.imag)/E)
   assert boundary[0]>0 and abs(boundary[1])<1e-10 and boundary[2]<0
   rows.append(dict(axis=axis,a=a,b=b,time=t//5,relative=radius,certified=max(0,radius-math.sqrt(1e-24/(2*E))),E=E,slacks=boundary))
 assert len(rows)==225
 print(axis,min(rows,key=lambda x:x['certified']))
 return rows
if __name__=='__main__':
 out=[assess(d) for d in (0,1,2) if Path(f'{d}-300.bin').exists()]
 if len(out)==3:Path('distance.json').write_text(json.dumps(out,indent=1)+'\n')
