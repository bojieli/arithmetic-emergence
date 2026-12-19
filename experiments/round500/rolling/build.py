from pathlib import Path
s=Path('../../round494/moving/long.py').read_text()
s=s.replace("v=dict(rest=0,boost=.5,kick=.5,slow=.1)[mode]","prep,H=mode.split(':');H=float(H);v=0.;assert prep in ('bare','tan')")
s=s.replace("if mode=='boost':p=g*(p-v*cost*b)","p+=H*(q+r*b) if prep=='tan' else H")
s=s[:s.index('hist=cp.empty')]+'''nt=220 if not H else (200 if dx==1 else 100)
hist=cp.empty((nt+1,125,25))
for j in range(nt+1):
 hist[j]=X[:,N//2,N//2,N//2-12:N//2+13]
 if j%20==0:
  cp.cuda.Stream.null.synchronize();print(j/2,time.time()-t,flush=True)
 if j<nt:
  for _ in range(round(.5/dt)):
   drift(P,np.float64(dt),X);kick(X,P,dt)
np.save(out,hist.get())
'''
s=s.replace('nt=220 if not H','nt=(220 if dx==1 else 112) if not H')
Path('roll.py').write_text(s)
s=s.replace("('bare','tan')","('bare','tan','shift')").replace("if prep=='tan'","if prep!='bare'").replace('w*g*v*z','(-w*H*r**2/2 if prep=="shift" else 0.)')
Path('shift.py').write_text(s)
