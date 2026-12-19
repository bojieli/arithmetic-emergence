from score import *
from self_acquire import tasks
def frame(v,d,off=0,zc=0):
 v=v[4*off:]+v[:4*off]
 pair=array('d',[x for i,x in enumerate(v) if i%4<2])
 o=observe(pair,d)
 w=[complex(x,y)*roots(5)[zc].conjugate() for x,y in zip(v[2::4],v[3::4])]
 u=[sum(w[i::5])*.005/d for i in range(5)]
 A=sum(u);B=sum(a*b for a,b in zip(u,roots(5)))
 o.update(A=A,B=B)
 R=A*B.conjugate()
 def read(z,t=1e-12,mis=0):
  if min(abs(A),abs(B))>1e-6:return classify(z*(R/abs(R))*roots(5)[mis].conjugate(),t)
 return o,[read(o['z']),read(o['z'],1e-10),read(o['intensity']) if o['mass']>=1e-6 else None,read(o['z'],mis=1),classify(o['z'])]
def records():
 x=array('d',Path('self.bin').read_bytes());ix=0;out=[]
 if sys.byteorder!='little':x.byteswap()
 for job in tasks():
  tag,d,q,a,b,spin,law,g,L,ca,amp,pil,ps,bs,ox,mode,alpha,beta,cp=job
  n=d*5*L
  target=q*a*b%5 if min(a,b)>=0 and g else None
  for j,t in enumerate([0,2.4,4.8,6.4]):
   peak=x[ix];v=x[ix+1:ix+4*n+1];ix+=4*n+1
   o,dec=frame(v,d)
   views=[frame(v,d,h,(2*h+1)%5)[1] for h in range(5)] if j==3 else []
   out.append(dict(tag=tag,d=d,q=q,a=a,b=b,t=t,target=target,peak=peak,stats=o,dec=dec,views=views))
 assert len(x)==ix
 return out
if __name__=='__main__':
 rows=records()
 Path('self.json').write_text(json.dumps(rows,default=lambda z:[z.real,z.imag],allow_nan=False,separators=(',',':'))+'\n')
 print('peak',max(r['peak'] for r in rows),'inconsistent',sum(w[:4]!=r['dec'][:4] for r in rows for w in r['views']))
 for tag in dict.fromkeys(r['tag'] for r in rows):
  v=[r for r in rows if r['t']==6.4 and r['tag']==tag]
  live=[r for r in v if r['target']!=None];null=[r for r in v if r['target']==None]
  print(tag,'min/max A,B,Z,I',*['%.4g/%.4g'%(min(abs(r['stats'][k]) for r in live or null),max(abs(r['stats'][k]) for r in live or null)) for k in ('A','B','z','intensity')])
  print(*[Counter(None if r['dec'][i]==None else (r['dec'][i]-r['target'])%5 for r in live) for i in range(5)],'false',*[sum(r['dec'][i]!=None for r in null) for i in range(5)])
  if len(v)>3:
   for t in [0,2.4,4.8]:
    print(t,Counter(None if r['dec'][0]==None else (r['dec'][0]-r['target'])%5 for r in rows if r['tag']==tag and r['t']==t and r['target']!=None))
