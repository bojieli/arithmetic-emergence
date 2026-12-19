from score import *
def runlag(w,l,h):
 tp,amp=cases[l]
 fn=f'data/lag_{l}_{h}'
 for k in (1,2):
  with open(fn+f'_{k}.dat','wb') as f:subprocess.run(['./lag',*map(str,(k,w,tp,h,4,amp,128,96))]+([fn+'.txt'] if k==2 else []),stdout=f,check=True)
  if k==1:np.savetxt(fn+'.txt',np.loadtxt(fn+'_1.dat')[:,-4],fmt='%.17g')
def scorelag(w,l,h):
 r=[];z=[];S=[];O=[]
 for k in (1,2):
  d=np.loadtxt(f'data/lag_{l}_{h}_{k}.dat')[:833];t=d[:,0]
  x=d[:,-4]
  if k==1:ref=x.copy()
  else:assert np.array_equal(x,ref)
  f=np.loadtxt(filename(k,w,'rest',h,4))
  q=d[:,-3]+1j*d[:,-2];p0=-np.unwrap(np.angle(f[:,7]+1j*f[:,8]));p=-np.unwrap(np.angle(q))
  r.append(PchipInterpolator(p0-p0[0],f[:,0],extrapolate=False)(p-p[0]))
  z.append(min(abs(q)/abs(q[0])));S.extend(np.diff(p));O.append(min(d[512:,-1]))
 v=np.diff(x)*4/c
 assert max(abs(v))<.40001 and np.isfinite(r).all()
 T=np.r_[0,np.cumsum(np.sqrt(1-v*v)/4)]
 i,j=np.where((t[:,None]>=128)&(T[None,:]-T[:,None]>=32))
 a,b=[1e6*((u[j]-u[i])/(T[j]-T[i])-1) for u in r]
 return dict(name=l,h=h,v=np.polyfit(t[512:],x[512:],1)[0]/c,maxV=max(abs(v)),amp=min(z),retain=min(O),step=min(S),hi=max(S),k1=top(a),k2=top(b),gap=top(b-a),n=len(i),bad=sum((abs(a)>500)|(abs(b)>500)|(abs(b-a)>500)))
rows=[]
for h in [.25,.125]:
 for l in ['rest','full','square']:
  import sys
  if 'full' in sys.argv:runlag(12,l,h)
  row=scorelag(12,l,h)
  print(*row.values(),flush=True);rows.append(row)
save('lag',rows)
