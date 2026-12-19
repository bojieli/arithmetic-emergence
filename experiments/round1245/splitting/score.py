from measure import *
from spin import *
from scipy.integrate import cumulative_trapezoid
def stats(x):
 y=np.where(x>=.5)[0]
 return y[0]*.5 if len(y) else -1.
def tracker(kind,w):
 u=np.load(kind+'.npz')
 t=u['t'];data=u['profiles']
 r=np.arange(1,225,dtype=float)
 P=[]
 for v in data:
  A,G=[np.interp(r,r[:48],z,right=0.) for z in v.T[1:]]
  U=np.interp(r,r[:48],-v[:,0])
  U[48:]=U[47]*48/r[48:]
  prof=(r,A,G,U,w)
  q=sum(propagated(kind,1,profile=prof).values())
  s,d=coeff(kind,1,profile=prof)
  P.append([q,s,d])
 P=np.array(P)
 return lambda x:np.interp(x,t,P[:,0]),lambda x:tuple(np.interp(x,t,z) for z in P.T[1:])
def main():
 records=[]
 scoring=[]
 for kind in ['gauss','ground']:
  for file in sorted(list(root.glob(kind+'*.csv'))+list(Path('.').glob('*_'+kind+'_*_3072.csv'))):
   t,d,y=obs(file)
   z=np.genfromtxt(file,names=True,delimiter=',')
   records.append(dict(name=file.stem,firsthalf=stats(y),reversed=y.max(),dmax=abs(d).max(),final=d[-1],revfinal=y[-1],ret=min(z['inner']/z['non']),drift=max(abs(z['total']/z['total'][0]-1)),amp0=min(abs(z['ar']+1j*z['ai']))/abs(z['ar'][0]),amp1=min(abs(z['br']+1j*z['bi']))/max(abs(z['br'][0]),1e-20)))
  t,D,Y=obs(root/f'{kind}_0.5_4_3072.csv')
  q=sum(propagated(kind).values());sd=coeff(kind)
  w0=profiles(kind)[-1]
  wm=np.array([.38525887,.33514368]) if kind=='gauss' else np.array([.39433022,.34228347])
  pred={'local':lambda _:sum(local(kind).values()),'frozen':lambda _:q}
  X=t.copy()
  save_data=dict(t=t,obsD=D,obsY=Y)
  for key in ['local','frozen','spin','tracked','track_measured']:
   if key in pred:
    u=pred[key](0).real*t
    v=np.sin(.5*u)**2
   elif key=='spin':
    u,v=spin(t,lambda _:q,lambda _:sd)
   else:
    a,b=tracker(kind,w0 if key=='tracked' else wm)
    u,v=spin(t,a,b)
   save_data[key+'D']=u;save_data[key+'Y']=v
   scoring.append(dict(kind=kind,key=key,half=stats(v),d512=u[1024],d1024=u[2048],d2048=u[4096],d3072=u[-1],y3072=v[-1],drms=np.mean((D-u)**2)**.5,yrms=np.mean((Y-v)**2)**.5))
  np.savez_compressed(kind+'_score.npz',**save_data)
 save('measurements',records)
 save('score',scoring)
if __name__=='__main__':main()
