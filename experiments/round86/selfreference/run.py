from modes import *
from array import array
def observe(exe,N,l,j,M,a,b,tw=1,rev=0,common=0,mask=15,refshift=0,eps=.01,alltimes=0):
 data=f'{N} {tw} {M} {alltimes}\n{l} {j} {a} {b} {rev} {common} {mask} {refshift} {eps}\n'+launch(2*pi/N,l,j)
 raw=array('d',subprocess.check_output([exe],input=data.encode()))
 assert len(raw)==N*50*(4*M if alltimes else 1)
 return raw
def total(raw,dd=0):
 if dd==0:return [m.fsum(raw[i:i+50])/50 for i in range(0,len(raw),50)]
 scale=10**dd
 out=[]
 for i in range(0,len(raw),50):
  count=0
  for v in raw[i:i+50]:
   a,b=v.as_integer_ratio()
   div,rem=divmod(a*scale,b)
   count+=div+int(2*rem>b or (2*rem==b and div%2))
  out.append(count/(50*scale))
 return out
def dot(a,b):
 return m.fsum(x*y for x,y in zip(a,b))
@cache
def weights(N,bands,r=32):
 # Twice reorthogonalized QR. Build four rows of the pseudoinverse.
 cols=[]
 for k in bands:
  cols.append([m.cos(2*pi*k*w/N) for w in range(-r,r+1)])
  if k and 2*k!=N:cols.append([-m.sin(2*pi*k*w/N) for w in range(-r,r+1)])
 U=[]
 R=[]
 for v in cols:
  c=[0.]*len(U)
  for rep in range(2):
   for i,u in enumerate(U):
    a=dot(u,v)
    c[i]+=a
    v=[x-a*y for x,y in zip(v,u)]
  norm=m.sqrt(dot(v,v))
  assert norm>1e-12
  U.append([x/norm for x in v])
  R.append(c+[norm])
 rows=[]
 for i in range(4):
  w=[]
  for k,col in enumerate(R):w.append(((k==i)-dot(w,col))/col[-1])
  row=[dot(w,v) for v in zip(*U)]
  assert max(abs(dot(row,col)-(k==i)) for k,col in enumerate(cols))<1e-7
  rows.append(row)
 return rows
def fcoef(z,k):
 N=len(z)
 return 2*sum(x*cmath.exp(-2j*pi*k*w/N) for w,x in enumerate(z))/N
def local(z,h,rows):
 n=len(z)
 r=len(rows[0])//2
 sample=[z[i%n] for i in range(h-r,h+r+1)]
 a,b,c,d=[dot(row,sample) for row in rows]
 return complex(a,b),complex(c,d)
def phase(a,b):
 if min(abs(a),abs(b))<=1e-11:return None,None
 phi=cmath.phase(-a*a*b.conjugate())
 return round(-phi*5/(2*pi))%5,phi
def assess(z,x,y):
 cls,phi=phase(x,y)
 err=abs(cmath.phase(cmath.exp(1j*(phi+2*pi*z/5)))) if cls!=None else None
 return (cls,err)
def stats(rows):
 return dict(right=sum(p==cls for p,cls,err in rows),wrong=sum(cls!=None and p!=cls for p,cls,err in rows),
    silent=sum(cls==None for p,cls,err in rows),max_error=max((err for p,cls,err in rows if err!=None),default=None))
def evaluate(exe,N,l,j,M,settings=None,full=False):
 config=settings or {}
 terms=cross(N,l,j)
 bands=(1,2,*sorted(set(terms)-{1,2}))
 results={}
 cases=[(1,i) for i in range(5)]
 if full:cases+=[(a,b) for a in range(5) if a!=1 for b in range(5)]
 eq={}
 means=[]
 for a,b in cases:
  raw=observe(exe,N,l,j,M,a,b,**config)
  p=(0 if config.get('common',0) or config.get('tw',1)==0 else (-1 if config.get('rev',0) else 1)*a*b+2*config.get('refshift',0))%5
  for dd in ([0] if settings or a!=1 else [0,13,12,11,10]):
   z=total(raw,dd)
   if a==1 and dd==0:eq[b]=z
   if full and a!=1:assert z==eq[p]
   x,y=fcoef(z,1),fcoef(z,2)
   if dd==0:means.append(dict(a=a,b=b,expected=p,observed=phase(x,y),Z1=x,Z2=y))
   for mode,R in [('global',None),('all',weights(N,bands)),('low',weights(N,(1,2)))]:
    key=mode+str(dd)
    rs=results.setdefault(key,[])
    for site in range(13 if R else 1):
     vals=(x,y) if not R else local(z,site*N//13,R)
     rs.append([p,*assess(p,*vals)])
 out=dict(N=N,m=l,n=j,blocks=M,terms=terms,config=config,means=means,summary={k:stats(v) for k,v in results.items()})
 if settings==None:
  x,y=[fcoef(total(observe(exe,N,l,j,M,1,0,mask=mask)),i) for i,mask in [(1,3),(2,12)]]
  out['solo']=[x,y]
  out['interference']=[max(abs(r['Z1']/x*cmath.exp(-4j*pi*r['expected']/5)-1) for r in means),
           max(abs(r['Z2']/y-1) for r in means)]
 if config.get('common',0) or config.get('tw',1)==0:assert all(a==eq[0] for a in eq.values())
 return out
def main():
 out=[]
 with tempfile.TemporaryDirectory() as tmp:
  exe=tmp+'/self'
  subprocess.run(['c++','-O3','-std=c++17','self.cpp','-o',exe],check=True)
  for target in range(250,1251,125):
   vals=[schedule(n) for n in range(target-60,target+61) if n%10==0]
   _,N,l,j,M,*rest=min(vals)
   r=evaluate(exe,N,l,j,M,full=(N==550))
   print(N,r['summary']['global0'],r['summary']['all0'],r['interference'],flush=True)
   out.append(r)
  for kw in [dict(mask=15-i) for i in (1,2,4,8)]+[dict(common=1),dict(tw=0),dict(refshift=1),dict(rev=1),{}]:
   r=evaluate(exe,550,14,95 if kw else 13,34,settings=kw)
   print(kw,r['summary']['global0'],r['summary']['all0'],flush=True)
   out.append(r)
 Path('results.json').write_text(json.dumps(out,indent=1,allow_nan=False,default=lambda z:[z.real,z.imag])+'\n')
if __name__=='__main__':main()
