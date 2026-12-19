from compare import *
from symmetric import cases
ref=dict(Zfree='freeoff',Zband='bandoff',Zlarge='largeoff',Zfine='fineoff',ZT='Toff',ZTfine='Tfineoff')
if __name__=='__main__':
 o={}
 for k in cases:
  if not Path(k+'.npz').exists():continue
  x,I,p,c=load(k);z=np.argmax(p[0])
  if k=='Zsource':
   print('source_only',np.max(abs(x[:,z]-x[:,(-z)%5])));continue
  q,_=readings(k);t,_=readings(ref.get(k,'off'))
  n=min(len(q),len(t));d=q[:n]-t[:n];t=t[:n]
  A=I[1]/(4*np.pi*24)
  mask=(t>=36)&(t<=48);pred=A*(t-24)
  assert np.all(np.isfinite(x))
  ratio=d[mask]/pred[mask]
  print(k,sum(mask),*['%.9g'%v for v in [I[2]/I[0]-1,I[3],max(abs(d[t<=12])),min(d[mask]),max(d[mask]),min(ratio),np.median(ratio),max(ratio)]])
  o[k]=[t.tolist(),d.tolist(),pred.tolist()]
 if 'Z'in o:
  for k in ['Zminus','Zquarter','Zhalf','Zdouble','Zlarge','Zfine','ZT','ZTfine']:
   if k not in o:continue
   t,y,p=np.array(o[k]);v=(t>=36)&(t<=48)
   r,x,u=np.array(o['Z']);a=(r>=36)&(r<=48)
   print('rel',k,max(abs((y[v]/p[v])/(x[a]/u[a])-1)))
 Path('symmetry.json').write_text(json.dumps(o,indent=2))
