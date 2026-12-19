import json,math,sys
from array import array
from pathlib import Path
from statistics import mean
out=[]
for N in (400,800):
 m=N//2+1;L=640*3*m
 d=array('d')
 with open(str(N)+'.bin','rb') as f:
  d.fromfile(f,6*L)
  assert not f.read()
 if sys.byteorder!='little':d.byteswap()
 means={}
 for l in Path(str(N)+'.log').read_text().splitlines():
  if l.startswith('mean '):
   _,k,a,t,val=l.split()
   means[int(k),int(a),int(t)]=float(val)
 for k in (0,1):
  c2=1+.04*[.25,.20890894205034952][k]
  for end in [320,480,640]:
   rows=[]
   for j in (1,2,3):
    h=.2*math.sqrt(j)
    def read(i):
     z=[]
     for n in range(end-40,end):
      ix=3*k*L+(n*3+j-1)*m+i
      a,b,u=d[ix],d[ix+L],d[ix+2*L]
      z.append(((a-b)/2,(a+b)/2-u,abs(a)-abs(b)))
     return list(map(mean,zip(*z)))
    for i in range(1,m-1):
     r=h*i
     if r<8-1e-9 or r>24+1e-9:continue
     a,e,b=read(i)
     factor=4*math.pi*c2*r
     grad=(read(i-1)[0]-read(i+1)[0])/(2*h)
     rows.append(dict(j=j,r=r,potential=a*factor,ratio=grad*r*factor,even=e*factor,amplitude=b*factor/2))
   err=[x['ratio']-1 for x in rows]
   zero=(means[k,1,end]-means[k,-1,end])/2
   r=dict(N=N,k=k,end=end,mean=zero,rms=math.sqrt(mean(x*x for x in err)),maximum=max(map(abs,err)),amplitude=max(abs(x['amplitude']) for x in rows),even=max(abs(x['even']) for x in rows),samples=rows)
   out.append(r)
   print(*(round(x,9) for x in list(r.values())[:-1]))
Path('results.json').write_text(json.dumps(out,indent=1))
