from pathlib import Path
import math,cmath,json,sys
from array import array
from statistics import mean
def data(sign):
 d=array('d')
 with open(str(sign)+'.bin','rb') as f:
  d.fromfile(f,36*256*61*3)
  assert not f.read()
 if sys.byteorder!='little':d.byteswap()
 return d
P=data(1);M=data(-1)
out=[]
for a in range(-1,5):
 for b in range(-1,5):
  row=dict(a=a,b=b)
  offset=((a+1)*6+b+1)*183*256
  y=[mean((P[i]-M[i])/4 for i in range(offset+216*183+3*j+2,offset+256*183,183))*4*math.pi*(1+.04*.20890894205034952)*.2*(j+30) for j in range(61)]
  row['ratio']=y;row['rms']=math.sqrt(mean((x-1)**2 for x in y));row['worst']=max(abs(x-1) for x in y)
  for sign,d in [('positive',P),('negative',M)]:
   signals=[]
   for t in range(2,256):
    p=offset+t*183
    z=sum(complex(d[i],d[i+1])**2 for i in range(p,p+183,3))/61
    signals.append((math.sqrt(abs(z)),3*round(cmath.phase(z)*5/math.tau)%5))
   row[sign]=signals
  out.append(row)
for threshold in [1e-12,2e-10,1e-9]:
 for s in ['positive','negative']:
  q=[x for x in out if x['a']>=0 and x['b']>=0]
  c=[x for x in out if x['a']<0 or x['b']<0]
  hits=[[int(mag>threshold and pred==x['a']*x['b']%5) for mag,pred in x[s]] for x in q]
  print(threshold,s,'correct at 20, full, late, missing, false total, false at20, false late',sum(h[19] for h in hits),sum(map(sum,hits)),sum(sum(h[-40:]) for h in hits),sum(mag<=threshold for x in q for mag,_ in x[s]),sum(mag>threshold for x in c for mag,_ in x[s]),sum(x[s][19][0]>threshold for x in c),sum(mag>threshold for x in c for mag,_ in x[s][-40:]))
print('worst rms and max pair',max(x['rms'] for x in q),max(x['worst'] for x in q),'maximum control',max(v for x in c for k in ['positive','negative'] for v,_ in x[k]))
Path('results.json').write_text(json.dumps(out,indent=1))
