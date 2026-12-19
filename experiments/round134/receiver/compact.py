from score import *
from extra import extra
from functools import cache
@cache
def weights(L,m,k):
 modes=[0,-1,1,-2,2]+([-5,5] if m==3 else [])
 roots={n:cmath.exp(-1j*math.tau*n/L) for n in modes}
 # Lagrange interpolation in the unit-circle coordinate.
 poly=[2*roots[k]**m]
 for n in modes:
  if n==k:continue
  poly=[(u-v*roots[n])/(roots[k]-roots[n]) for u,v in zip([0]+poly,poly+[0])]
 err=max(abs(sum(z*roots[n]**(j-m) for j,z in enumerate(poly))-(2 if n==k else 0)) for n in modes)
 assert err<1e-9
 return poly,sum(abs(z) for z in poly)
def judge(v,m,i,L,k):
 if m==0:return harmonic(v[i:]+v[:i],k),2
 poly,g=weights(L,m,k)
 return sum(z*(v[(i+j-m)%L]-v[i]) for j,z in enumerate(poly)),g
def margin(u,r,gu,gr,target):
 if target==None:return max(0.,(1e-10-abs(u))/gu,(1e-9-abs(r))/gr)
 err=abs(cmath.phase((u*u*r.conjugate())**2*cmath.exp(-4j*delta*target)))
 bot=0.;top=min((abs(u)-1e-10)/gu,(abs(r)-1e-9)/gr)
 if err>=math.pi/5 or top<=0:return 0.
 for _ in range(40):
  mid=(bot+top)/2
  if err+4*math.asin(gu*mid/abs(u))+2*math.asin(gr*mid/abs(r))<math.pi/5:bot=mid
  else:top=mid
 return bot
def analyze():
 out=[]
 for name,panels in [('records.bin',groups()),('extra.bin',extra())]:
  raw=array('d',Path(name).read_bytes())
  if sys.byteorder!='little':raw.byteswap()
  ix=0
  for (L,q),jobs in panels:
   for tag,a,b,k,g,mu,n,amp,mis in jobs:
    row=raw[ix+12*L:ix+18*L];ix+=24*L
    if tag not in ('array','array-off'):continue
    target=None if min(a,b)<0 or not g else q*a*b%5
    v=[row[j]+row[j+1]-row[j+2] for j in range(0,len(row),6)]
    for m in [0,2,3]:
     errors=[];limits=[];ok=miss=blank=0
     for i in range(L):
      u,gu=judge(v,m,i,L,1);r,gr=judge(v,m,i,L,2)
      d=dec(u*u*r.conjugate(),4) if abs(u)>1e-10 and abs(r)>1e-9 else None
      ok+=d==target;blank+=d==None
      miss+=d!=target and d!=None
      limits.append(margin(u,r,gu,gr,target))
      errors.append(abs(u-harmonic(v[i:]+v[:i],1)))
     out.append(dict(a=a,b=b,q=q,g=g,m=m,L=L,target=target,ok=ok,miss=miss,blank=blank,gu=gu,gr=gr,err=max(errors),margin=min(limits)))
  assert ix==len(raw)
 return out
if __name__=='__main__':
 rows=analyze()
 for L in [20,40,60]:
  for m in [0,2,3]:
   cases=[r for r in rows if (r['L'],r['m'])==(L,m)]
   live=[r for r in cases if r['target']!=None];omit=[r for r in cases if r['target']==None]
   print(L,m,'active ok,miss,blank',*[sum(r[k] for r in live) for k in ['ok','miss','blank']],'null ok,miss',*[sum(r[k] for r in omit) for k in ['ok','miss']],'err',max(r['err'] for r in cases),'G',cases[0]['gu'],cases[0]['gr'],'noise',min(r['margin'] for r in cases))
 Path('compact.json').write_text(json.dumps(rows,allow_nan=False,separators=(',',':'))+'\n')
