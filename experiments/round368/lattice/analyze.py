from score import *
import csv
def traces(name):
 cfg,a,y,m,A,B=get(name)
 N,R,dt,T,samp,bc,lin,amp,seed,damp,width=cfg['args']
 assert np.all(np.isfinite(a))
 assert a[-1,0]==T and np.all(np.diff(a[:,0])==samp)
 n=y['tn'];w0=2*math.asin(dt*m/2)/dt
 y['conditional']=y['h2']/y['a1']
 y['j12']=y['j1']+2*y['j2']
 y['s0Q']=np.full(len(n),np.nan)
 V0=J0=np.nan
 if a.shape[1]>=58:
  V=a[:,31]+2*a[:,32];J=a[:,33]+2*a[:,34];V0=V[0];J0=J[0]
  assert (V+1e-9>=abs(J)).all()
  y.update(c1=a[:,31]/V0,c2=a[:,32]/V0,V=V/V0,J=J/J0,V1=a[:,37]/V0,V2=a[:,38]/V0,J1=a[:,39]/J0,J2=a[:,40]/J0,Vfrac=a[:,38]/V,vrms=np.sqrt(a[:,41]/V)/R,Vfrac1=a[:,36]/a[:,31],Jfirst=a[:,33]/J0,Jsecond=a[:,34]/J0,c2out=a[:,43]/V0,s0Q=a[:,45])
 if a.shape[1]>=61:
  for i in range(3): y['ex%d'%i]=a[:,58+i]/a[0,11]
  y['discrep']=y['ex0']+y['ex1']+y['ex2']-y['export']
 windows=[('all',0,n[-1]),('early',1,4),('fourth',3,4),('first',0,1),('settled',7,10),('mid',10,30),('late',50,100),('last',max(n[-1]-3,0),n[-1])]
 for title,a0,b in windows:
  mask=(n>=a0)&(n<=b)
  if mask.sum()<2 or n[-1]<b:continue
  t=y['t'][mask]
  data=dict(name=name,window=title,N=N,R=R,dt=dt,bc=bc,seed=seed,tB=B,t0=t[0],t1=t[-1],tmax=T/B,A0=A,J0=J0,V0=V0,E0=a[0,11])
  f,p=np.polyfit(t,y['phase'][mask],1)
  data.update(omega=-f,detune=(w0+f)*B,deviation=np.std(y['phase'][mask]-f*t),error=max(abs(y['energy_err'][mask])))
  for k,v in y.items():
   u=v[mask]
   data[k]=u.mean()
   if k in ['s','swt','sbar','s0Q','h2','a2','J','J1','J2','V','V1','V2','c2','Jfirst','Jsecond','export','ex0','ex1','ex2','discrep','fidelity','rms','vrms','anisotropy','phase']:
    data.update({k+'_min':u.min(),k+'_max':u.max(),k+'_end':u[-1],k+'_sd':np.std(u),k+'_slope':B*np.polyfit(t,u,1)[0]})
  yield data
def names():
 for x in sorted(Path('.').glob('*.json')):
  j=json.loads(x.read_text())
  if 'args' in j and j['args'][3]>2:yield x.stem
def write(rows,filename):
 headers=list(dict.fromkeys(k for row in rows for k in row))
 with open(filename,'w')as f:
  w=csv.DictWriter(f,fieldnames=headers);w.writeheader();w.writerows(rows)
if __name__=='__main__':
 rows=[row for name in names() for row in traces(name)]
 write(rows,'metrics.csv')
 for row in rows:
  if row['window']!='fourth':continue
  print(row['name'],*['%.7g'%row.get(k,np.nan)for k in ['h2','V2','J2','s','detune','export_end','error']])
