from compare import *
def check(file):
 r,K,L=map(int,file.stem.split('-'))
 tag='axial' if K==1 else 'heavy'
 base,F=init(K);pred=phase(signal(file));n0=8001
 src=Path(f'../../round{r}/light/readings/k{K}{tag}.npz')
 if not src.exists():src=Path(f"observed/{r}/readings/k{K}{tag}.npz")
 if not src.exists():return []
 d=np.load(src);rows=[]
 for key in ['direct','causal']:
  n=8001 if key=='direct' else 7987
  x=d[key][:n];z=d[key+'q'][:n];p=phase(z)
  V=np.diff(x)
  if max(abs(V[2000:]))>=1:continue
  S=np.r_[0,np.sqrt(np.maximum(0.,1-V*V)).cumsum()]
  valid=max(abs(V))<1 and min(abs(z[2000:]))/abs(z[0])>.05 and min(np.diff(p))>0
  Y=F(p)
  if not np.isfinite(Y[2000:]).all():continue
  for code,C in [('boost',g*(t[:n]-v*x)),('age',S)]:
   if code=='age' and max(abs(V))>=1:continue
   P=F(PchipInterpolator(t,pred)(C))
   if not np.isfinite(P[2000:]).all():continue
   err=Y-P;record=scan(S+err,S,1000)
   sq=0.
   for i in range(2000,len(S)):
    j=np.searchsorted(S,S[i]+1000)
    if j>=len(S):break
    w=1e6*(err[j:]-err[i])/(S[j:]-S[i]);sq+=w@w
   rows.append(dict(r=r,K=K,L=L,path=key,code=code,valid=valid,peak=record['worst'],rms=np.sqrt(sq/record['n']),whole=1e6*(err[-1]-err[2000])/(S[-1]-S[2000])))
 return rows
if __name__=='__main__':
 rows=[]
 for f in sorted(Path('.').glob('11??-?-*.npz')):rows+=check(f)
 write('paths',rows)
