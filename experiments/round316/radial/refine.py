from solve import *
def spec(tag,h,a,end,N):
 x=np.arange(1,N)*(96./N);k=np.arange(1,N)*np.pi/96
 W=k*dst(x*profile(x,h,a,end)[0],type=1)/N
 m,p=masses(tag)
 L,i=np.unique((m*m).round(12),return_inverse=True)
 w=np.bincount(i,weights=p)
 ans=np.zeros(8)
 for e,f in zip(L,w):
  if f>1.e-14:
   freq=np.sqrt(e+(c*k)**2)
   ans+=f*np.array([np.dot(np.cos(t*freq),W) for t in times])
 return ans
def rerun(h,z):
 A=response('01234',h);B=response('01034',h)
 U=(z*A[:,1:]+(1-z)*B[:,1:])
 co=np.linalg.solve(U,A[:,0]-B[:,0])
 p=-z*co;q=(1-z)*co
 cost=energy(h,p,50.)
 end=brentq(lambda e:energy(h,q,e)['change']-cost['change'],45,55)
 cp=energy(h,p,50.);cn=energy(h,q,end)
 sp=extrema(h,p,50.);sn=extrema(h,q,end)
 A=response('01234',h,280);B=response('01034',h,280)
 vp=A[:,0]+A[:,1:]@p;vn=B[:,0]+B[:,1:]@q
 errors={}
 for N in ([131072,262144,524288] if h<.125 else [131072,262144]):
  a=spec('01234',h,p,50.,N)
  b=spec('01034',h,q,end,N)
  errors[N]=[float(np.max(abs(a-b))),float(np.max(abs(vp-a))),float(np.max(abs(vn-b)))]
 print('h',h,'z',z,'min slope',min(sp['margin'],sn['margin']),'sup',sn['peak'],'delta energy',cn['perturbation'],'residual',max(abs(vp-vn)),'err',errors,flush=True)
 return dict(h=h,z=z,positive=p.tolist(),negative=q.tolist(),end=end,cost_pos=cp,cost_neg=cn,shape_pos=sp,shape_neg=sn,values=vp.tolist(),raw=A[:,0].tolist(),raw_alt=B[:,0].tolist(),errors=errors,residual=max(abs(vp-vn)),diagonal=np.diag(U).tolist())
out=[rerun(h,z) for h,z in [(.25,0),(.125,0),(.0625,0),(.03125,0),(.25,.5),(.125,.5)]]
Path('refined.json').write_text(json.dumps(out,indent=1))
