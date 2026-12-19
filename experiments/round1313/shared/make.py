from pathlib import Path
def edit(f,*pairs):
 p=Path(f);s=p.read_text()
 for a,b in pairs:
  assert a in s
  s=s.replace(a,b)
 p.write_text(s)
for f in ['launch.py','fetch.py']:edit(f,('1304','1313'))
edit('launch.py',("'analyze.py',","'analyze.py','estimator.py','measure.py',"))
edit('monitor.py',('>=144','>=147'))
edit('jobs.py',('ae1301','ae1312'),('   for profile in [0,1]:yield rank,(1.25,h,d,profile,int(rank!=19),rank+65)','   if rank==19:yield rank,(1.25,h,d,1,0,84)\n   for probe in [1,2]:yield rank,(1.25,h,d,1,probe,rank+113)'))
edit('coupling.cu',('double eps=full?.01:0;','double eps=full==1?.01:full==2?.003:0;'),('row[13]={','row[388]={'),('if(fwrite(row,sizeof(double),13,stdout)!=13)', '''int m=13,R=lround(10/h);
    for(int i=R-1;i<=R+1;i++)for(int j=0;j<125;j++)row[m++]=1+x[offset+125*i+j]/(i*h);
    if(fwrite(row,sizeof(double),388,stdout)!=388)'''))
edit('estimator.py',('def solve(trace,h):','''def transform(c,lam):
 rho=c.mean(axis=1,keepdims=True);y=c-rho
 w=rho+lam*y
 U=rho*rho-1+2*rho*y+lam*y*y
 def apply(v):return w*v+(1-lam)*(y*v).mean(axis=1,keepdims=True)
 def inv(f):
  common=(1-lam)*(y*f/w).mean(axis=1,keepdims=True)/(1+(1-lam)*(y/w).mean(axis=1,keepdims=True))
  return (f-common)/w
 return U,apply,inv
def solve(trace,h,lam):'''),(' U=c*c-1\n Y=4*U+16*a/c\n Z=16*lap/c',' U0,apply,inv=transform(c,lam)\n U=U0\n Y=4*U+16*inv(a)\n Z=16*inv(lap)'),(' refit=np.sum((Y-U@g)*Z,axis=0)/np.sum(Z*Z,axis=0) if ok else np.full(125,np.nan)',''' refit=np.full(125,np.nan)
 if ok:
  obs=avg(a-apply(U0@g-4*U0)/16)
  curv=avg(lap)
  refit=np.sum(obs*curv,axis=0)/np.sum(curv*curv,axis=0)'''))
s=Path('remote.py').read_text().replace('observe(trace,h)','observe(trace,h,lam)').replace('solve(trace[:2401],h)','solve(trace[:2401],h,lam)').replace(' _,h,d,_,_,seed',' _,h,d,_,probe,seed').replace(' for i,e in enumerate([0,.001,.003,.006,.01]):',''' e=[0,.01,.003][int(probe)]
 z=a[:,:,5:9:2]+1j*a[:,:,6:9:2]-1j*(a[:,:,9:13:2]+1j*a[:,:,10:13:2])/mass
 p=np.unwrap(np.angle(z),axis=0)
 rates=(p[2400]-p[0])/1200
 err=(p[4800:]-p[2400:-2400])/(1200*rates)-1
 for i in range(5):
  lam=i/4
  worst=abs(np.column_stack((err[:,i],err[:,i,0]-err[:,i,1]))).max(0)
  steps=np.diff(p[:,i],axis=0)
  core=bool((abs(z[:,i]/z[0,i])>.05).all() and steps.min()>0 and steps.max()<np.pi)
  retention=float(a[:,i,2].min()/a[0,i,1])
  charge=float(abs(a[:,i,4]/a[0,i,4]-1).max())
  energy=float(abs(a[-1,i,0]/a[0,i,0]-1))''').replace('[1298,seed,i,','[1313,seed,int(probe),').replace('a[:,i,9:384]','a[:,i,13:]').replace('X.shape),h)','X.shape),h,lam)').replace('g,b,m,z,gap=result','g,b,m,reading,gap=result').replace('age,ok=readout(z)','age,ok=readout(reading)').replace('   rows.append(x)','''   timing=bool(x['readout'] and max(x['pair'],x['individual'])<=.0005)
   physical=bool(core and retention>=.5 and charge<.001 and energy<=1e-5 and worst.max()<=.0005)
   x.update(lam=lam,core=core,retention=retention,charge=charge,energy=energy,ordinary=float(worst[0]),central=float(worst[1]),firstpair=float(worst[2]),physical=physical,timing=timing,joint=timing and physical)
   rows.append(x)''')
Path('analyze.py').write_text('from estimator import solve\nfrom measure import *\nimport sys\n'+s[:s.index('print(json.dumps')]+'''digest,rows=run(sys.argv[1])
print(json.dumps(dict(sha256=digest,rows=rows),allow_nan=False))
''')
