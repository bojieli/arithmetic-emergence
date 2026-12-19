from calc import *
u=np.linspace(1/80**2,1/36**2,1025)
t=np.array(times)
k=np.arange(-6,7)
weight=np.array([math.comb(12,6+i)/4096 for i in k])
ix,iy,iz=np.ix_(k,k,k)
a,b,c=np.ix_(weight,weight,weight)
S=np.bincount((ix*ix+iy*iy+iz*iz).ravel(),weights=(a*b*c).ravel())
l=np.nonzero(S)[0]
S=S[l]
M=(alpha*(1+K0)*np.pi**2)*l
assert abs(S.sum()-1)<1e-12 and abs((S*l*l).sum()-130.5)<1e-10
E=float(np.linalg.norm(t**4)*(S*M**2).sum()*(u[1]-u[0])**2/96)
def grid(tag):
 B,P=eig(tag,np.array([0]),np.array([0]),1,1)
 # Merge eigenvalues within 1e-11 to speed evaluation.
 unique,idx=np.unique(np.round(B.ravel(),11),return_inverse=True)
 q=np.bincount(idx,weights=P.ravel())
 valid=q>1.e-15
 F=np.sqrt(alpha*K0*unique[valid,None]+M*u[:,None,None])
 W=(q[valid,None]*S).ravel()
 F=F.reshape(len(u),-1)
 x=np.array([np.cos(h*F)@W for h in t]).T
 n=np.linalg.norm(x,axis=1);y=x/n[:,None]
 angle=np.arccos(np.clip((y[1:]*y[:-1]).sum(axis=1),-1,1))
 m=np.minimum(n[1:],n[:-1])*np.cos(angle/2)
 delta=2*np.sin(angle/4)+2*(E+1.e-8)/m
 return y,float(np.max(delta)),float(m.min()),x
ref=r['ref']
y,dev,n,raw=grid(ref)
out={}
for tag in tags:
 if tag==ref:continue
 v,dx,nx,_=grid(tag)
 z=np.abs(v@y.T)
 i,j=np.unravel_index(np.argmax(z),z.shape)
 d=math.sqrt(max(0,2-2*z[i,j]))
 out[tag]=dict(gap=d,negative=float(1/np.sqrt(u[i])),positive=float(1/np.sqrt(u[j])),bound=dx,norm=nx,remaining=d-dx)
worst=min(out,key=lambda k:out[k]['gap'])
limit=min(out,key=lambda k:out[k]['remaining'])
radius=out[worst]['gap']/2
print('E',E,'positive',dev,n,'radius',radius,'closest',worst,out[worst],'limiting',limit,out[limit])
print('min',min(radius-dev,out[limit]['remaining']-radius))
Path('bounds.json').write_text(json.dumps(dict(E=E,design=out,radius=radius,positive_bound=dev,positive_min=n,curve=raw.tolist())))
