from pathlib import Path
def edit(f,*pairs):
 p=Path(f);s=(Path('../../round1340/compact')/f).read_text()
 for a,b in pairs:
  assert a in s,a
  s=s.replace(a,b)
 p.write_text(s)
for f in ['launch.py','fetch.py']:edit(f,('ae1340','ae1347'))
edit('jobs.py',('ae1339','ae1346'),('[1.5,1.75]','[1.75]'))
edit('monitor.py',('>=48','>=24'),('range(600)','range(1200)'))
edit('estimator.py',(' lap=((10+h)*(trace[m:-m,2]-c)+(10-h)*(trace[m:-m,0]-c))/(10*h*h)',''' left=(10-h)*(trace[m:-m,0]-c)/(10*h*h)
 right=(10+h)*(trace[m:-m,2]-c)/(10*h*h)'''),(' Z=16*inv(lap)',' L,R=16*inv(left),16*inv(right)'),(' U,Y,Z=map(avg,(U,Y,Z))',' U,Y,L,R=map(avg,(U,Y,L,R))'),('np.column_stack((Y,Z))','np.column_stack((Y,L,R))'),(''' cy,cz=np.hsplit(coef,2)
 y=Y-U@cy
 z=Z-U@cz
 B=np.sum(y*z,axis=0)/np.sum(z*z,axis=0)
 adj=cy-B*cz''',''' cy,cl,cr=np.hsplit(coef,3)
 def pair(y,l,r):
  dot=lambda a,b:np.sum(a*b,axis=0)
  ll,lr,rr,yl,yr=dot(l,l),dot(l,r),dot(r,r),dot(y,l),dot(y,r)
  det=ll*rr-lr**2
  return np.stack([yl*rr-yr*lr,yr*ll-yl*lr])/np.where(det>1e-12*ll*rr,det,np.nan)
 B=pair(Y-U@cy,L-U@cl,R-U@cr)
 adj=cy-B[0]*cl-B[1]*cr'''),('refit=np.full(125,np.nan)','refit=np.full((2,125),np.nan)'),('''  curv=avg(lap)
  refit=np.sum(obs*curv,axis=0)/np.sum(curv*curv,axis=0)''','''  refit=pair(obs,avg(left),avg(right))'''),('np.linalg.norm(z)/np.linalg.norm(Z)','rank'))
edit('coupling.cu',('__global__ void kick','''__host__ __device__ double bond(double B,int i,int j,int b){
 double contrast=b==0?0.:b==1?.05:b==2?.15:b==3?.30:.50;
 return B/(1.+(((i+j/5)&1)?contrast:-contrast));
}
__global__ void kick'''),('acc=B*(x[k+j-125]+x[k+j+125]-2*u)/(h*h);','''acc=B*(x[k+j-125]+x[k+j+125]-2*u)/(h*h);
  if(blockIdx.y){
   double l=bond(B,i-1,j,blockIdx.y),rr=bond(B,i,j,blockIdx.y);
   acc=(l*(x[k+j-125]-u*(i-1.)/i)+rr*(x[k+j+125]-u*(i+1.)/i))/(h*h);
  }'''),('sqrt(B)*T','sqrt(2*B)*T'),('double eps=0;', 'double eps=.006;'),('eps=c==0?.001:c==1?.003:c==2?.006:.01;', 'eps=0;'),('D=0,K=0','D=0,weight=0,K=0'),('D+=slope;K+=.5*p[k]*p[k];J+=.5*B*slope*slope;', '''double coeff=bond(B,i,j,b);
      D+=coeff*slope;weight+=coeff;K+=.5*p[k]*p[k];J+=.5*coeff*slope*slope;'''),('G=J-B*D*D/250','G=J-.5*D*D/weight'))
edit('analyze.py',('from fit import continuous',''),('e=[0,.001,.003,.006,.01][i]','e=.006;contrast=[0,.05,.15,.30,.50][i]'),('[1340,seed,i,','[1340,seed,3,'),('''   estimate,B=continuous(observed,h)
   identified=bool(estimate is not None and abs(estimate-lam)<.01 and B>0 and abs(np.sqrt(B/truthB)-1)<.01)
   result=observe(observed,h,estimate) if B is not None and B>0 else None''','''   result=observe(observed,h,lam)
   identified=False'''),('x=dict(seed=seed','x=dict(contrast=contrast,local_error=None,effective_error=None,estimate=None,split=None,seed=seed'),('    inferred=bool(exact and np.ptp(b)<=.05 and np.max(abs(np.sqrt(b/truthB)-1))<.01)','''    parity=(round(10/h)+perm//5)%2
    right=np.where(parity,contrast,-contrast)
    local=truthB/(1+np.stack([-right,right]))
    harmonic=2/(1/b[0]+1/b[1])
    le=float(np.max(abs(np.sqrt(b/local)-1)))
    he=float(np.max(abs(np.sqrt(harmonic/truthB)-1)))
    identified=bool(le<.01 and he<.01)
    inferred=bool(exact and identified)
    x.update(local_error=le,effective_error=he,estimate=float(np.mean(harmonic)),split=float(np.median(abs(b[1]-b[0])/(b[1]+b[0]))))'''),('estimate=estimate,B=B,',''))
edit('score.py',('==48','==24'),('of 48','of 24'),('[0,.001,.003,.006,.01][i//2]','.006'),('rows=[];','checks=[];rows=[];'),(' for i,x in enumerate', ''' ref=Path('../../round1340/compact')/f
 if ref.exists():
  y=json.loads(ref.read_text())['rows'][6]
  for k in ['retention','scaled','ordinary','central','firstpair','charge']:
   checks.append(abs(data['rows'][0][k]-y[k]))
 for i,x in enumerate'''),("  x['bias']=None if x['estimate'] is None else x['estimate']-x['lam']","  assert x['contrast']==[0,.05,.15,.30,.50][i//2]"),("groups[x['scale'],x['eps']","groups[x['scale'],x['contrast']"),("abs(x['bias']) for x in g if x['bias']","x['local_error'] for x in g if x['local_error']"))
with open('score.py','a') as f:f.write("\nprint('physical checks',len(checks),max(checks,default=None))\nassert max(checks,default=0)<1e-7\n")
