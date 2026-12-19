from run import *
def load(k):
 z=np.load(k+'.npz')
 return z['trace'], z['info'], z['probe'],json.loads(str(z['setup']))
def crossings(y,h):
 i=np.where((y[:-1]<0)&(y[1:]>=0))[0]
 return (i+y[i]/(y[i]-y[i+1]))*h
def score(k,off):
 b,bi,p,c=load(k);f,fi,_,_=load(off)
 z=np.argmax(p[0])
 assert z!=0
 q=lambda y:y[:,z]-y[:,(-z)%5]
 h=c['h'];u,v=[crossings(q(y),h) for y in (b,f)]
 n=min(len(u),len(v))
 t=v[:n];dt=u[:n]-t
 d=abs(c['d']);t0=abs(d)
 pred=bi[1]*np.maximum(t-t0,0)/(4*np.pi*d)
 early=t<=12;late=(t>=36)&(t<=48)
 err=bi[2]/bi[0]-1
 print(k,z,len(u),len(v),*['%.7g'%x for x in [err,max(abs(dt[early])),min(dt[late]),max(dt[late]),np.median(dt[late]/pred[late]),max(abs(q(b))) ]])
 return dict(times=t.tolist(),delay=dt.tolist(),pred=pred.tolist(),total_E=list(bi),z=int(z),count=[len(u),len(v)],late=int(late.sum()))
if __name__=='__main__':
 o={}
 for k in plans:
  if k.endswith('off')or k=='source':continue
  off=k+'off'if k+'off'in plans else 'off'
  if Path(k+'.npz').exists() and Path(off+'.npz').exists():o[k]=score(k,off)
 if Path('source.npz').exists():
  x,info,p,c=load('source');z=np.argmax(p[0])
  print('source only max readout',max(abs(x[:,z]-x[:,(-z)%5])))
 Path('results.json').write_text(json.dumps(o,indent=2))
