import os,glob,json,hashlib
import numpy as np
for root in ['/tmp/r477','/public-tools/r452','/public-tools/r487','/public-tools/r492']:
 if not os.path.isdir(root):continue
 print(root)
 for p in sorted(glob.glob(root+'/runs/*.args.json')):
  a=json.load(open(p));N=a['N'];ny=a['NY'];dt=a['dt'];p=p[:-10]
  d=[json.loads(l) for l in open(p+'.light.jsonl') if l.endswith('\n')]
  if not d:continue
  radius='Ec25' if root.endswith('452') else 'Ec50'
  z=[v for v in d if radius in v]
  if not z: continue
  print(p.split('/')[-1],a['rule'],N,ny,dt,int(d[-1]['t']),int(a['T']),int(a['pin']),end=' ')
  E=np.array([v[radius] for v in z]);y=np.sqrt([v['yvar'] for v in d])
  print('E/E0_ini,late5k,min/ini %.5g %.5g %.5g Yrms %.3g %.3g'%(E[0]/d[0]['E'],np.mean(E[max(len(E)-51,0):max(len(E)-1,1)])/d[0]['E'],E.min()/E[0],y[0],max(y)),end=' ')
  if root.endswith('452'):
   print('miss',sum(v['nl']==0 for v in z),sum(v['nl']==0 and v['Ec25']>.25*d[0]['E'] for v in z))
  elif root.endswith('477'):
   print('first10x',next((v['t'] for v,Y in zip(d,y) if Y>10*y[0]),'-'))
  else:
   print('firstY_1e-4',next((v['t'] for v,Y in zip(d,y) if Y*(N/96)**1.5>1e-4),'-'),end=' ')
   x=np.load(p+'.npy').reshape(-1,5,5,5)
   W=(x-1)@np.exp(4j*np.pi*np.arange(5)/5)
   t=np.arange(len(x))*2
   print('lastclock',t[-1],'hash',hashlib.sha256(x.tobytes()).hexdigest()[:16],end=' ')
   if t[-1]<1000:print();continue
   for key,S in [('local',W[:,0,0]),('vec',W),('mean',W[:,:,0].mean(1))]:
    S=S.reshape(len(t),-1)
    amp=np.linalg.norm(S,axis=1)
    ph=np.r_[0,np.cumsum(np.angle((S[:-1].conj()*S[1:]).sum(1)))]
    fit=np.polyfit(t[:500],ph[:500],1)
    err=ph-np.polyval(fit,t)
    print(key,'%.4f %.5g'%(amp.min()/amp[0],np.abs(err[500:]).max()),end=' ')
   ov=np.abs((W[0].conj()*W).sum((1,2)))/(np.linalg.norm(W[0])*np.linalg.norm(W,axis=(1,2)))
   print('minov',round(ov.min(),5))
