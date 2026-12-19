from intensity import *
def tt(v,d):
 n=unit(d);S=unpack(v)
 P=[[float(i==j)-x*y for j,y in enumerate(n)]for i,x in enumerate(n)]
 b=[[sum(S[i+1][j+1]*p[i]*q[j]for i in range(3)for j in range(3))for q in P]for p in P]
 t=sum(b[i][i]for i in range(3))/2
 return tuple((b[i-1][j-1]-P[i-1][j-1]*t)*(sqrt(2)if i!=j else 1)if i*j else 0j for i,j in idx)
def project(info,d,flat):
 def process(s):
  t,w,z,F,U=s
  factor=phase(U[0]).conjugate()if flat else 1
  f=lambda v:vector(tt(v,d),factor)
  return t,w,z,list(map(f,F)),f(U)
 return tuple(map(process,info))
def smooth_readout(x,t,L):
 a=2-L
 y=[(z-a*v+w)/L for z,v,w in zip(x,x[1:],x[2:])]
 return estimate(y,t)
@lru_cache(None)
def shot(r,n,p,q,g,N,flat,noise,oneway):
 info,d=create(r,n,p,q)
 info=project(info,d,flat)
 L=dot(d,d)
 ts=[];worst=div=0
 rng=Random(repr((r,n,p,q,noise)))
 for j in range(4):
  obs=[]
  for k,(_,now,_,a,b,c,Q,h,F)in enumerate(trajectory(info,d,j*pi/2+noise*rng.uniform(-1,1),g,N,True,oneway)):
   obs.append(abs(now[0][1])**2)
   if not k:ref=[sum(x)for x in Q];assert length(a)==length(b)==0
   if not oneway:
    worst=max(worst,*[abs(sum(x)-v)for x,v in zip(Q,ref)])
   else:
    worst=max(worst,abs(Q[0][0]+Q[1][0]+h-(ref0 if k else Q[0][0]+Q[1][0]+h)))
   if not k:ref0=Q[0][0]+Q[1][0]+h
   div=max(div,length(divergence(a,b,c,d)))
  ts.append(obs)
 t=info[0][0]
 a=phasecycle([smooth_readout(x,t,L)for x in ts])
 target=inner(info[1][4],info[0][4])*g*g/L/(sin(t)*info[0][1])
 return a,target,worst,div
def test(r,n,l,a,b,g=.002,N=65,flat=False,noise=0,oneway=False):
 target=features(r,0,1/n,(0,0,0))[0]+3.90*(1+K-K/n**2)
 v=[at(r,n,delta*x/l,delta*y/l,target)for x,y in box(a,b,l)]
 z=[shot(r,n,p,q,g,N,flat,noise,oneway)for p,q in zip(v,v[1:]+v[:1])]
 ref=1 if flat else exp(1j*tau*pow(r,-1,5)*a*b/5)
 def err(i):return abs(prod(phase(x[i])for x in z)-ref)if min(abs(x[i]) for x in z)>1e-13 else None
 return dict(r=r,n=n,l=l,a=a,b=b,g=g,N=N,flat=flat,noise=noise,oneway=oneway,err=err(0),forecast=err(1),contrast=min(abs(x[0])for x in z),
  predicted=min(abs(x[1])for x in z),relative=max(abs(x[0]-x[1])/max(1e-15,abs(x[1]))for x in z),charge=max(x[2]for x in z),div=max(x[3]for x in z))
if __name__=='__main__':
 rows=[]
 def log(opts,new):
  rows.extend(new)
  print(opts,len(new),sum(x['err'] is None for x in new),[max(x[k]or 0 for x in new)for k in ('err','forecast','relative','charge','div')],min(x['contrast']for x in new),flush=True)
 for opts in [{},{'flat':True},{'g':.001},{'g':.004},{'noise':.001},{'oneway':True}]:
  log(opts,[test(r,n,l,a,b,**opts)for r in ((1,-1,2,-2)if not opts else (1,2)) for n in ((1,4,2,8)if not opts else (2,)) for l in ((3,5)if not opts else (3,))for a,b in ([(1,1)]if n in [1,4]else [(2,3),(4,2)])])
  Path('empty.json').write_text(json.dumps(rows,indent=1))
