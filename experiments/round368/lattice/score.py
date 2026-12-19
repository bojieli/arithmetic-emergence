import sys,math,json,numpy as np
from pathlib import Path
def get(name):
 cfg=json.loads(Path(name+'.json').read_text());N,R,dt,T,sample,bc,lin,amp,seed,damp,width=cfg['args']
 a=np.loadtxt(name+'.txt');m,A,B=np.fromfile(f'profile{R}.bin',count=3)
 A=a[0,1];t=a[:,0];z=a[:,18]+1j*a[:,19];phi=np.unwrap(np.angle(z))
 y=dict(t=t,tn=t/B,phase=phi,a1=a[:,1]/A,a2=a[:,2]/A,j1=a[:,3]/A,j2=a[:,4]/A,rms=np.sqrt(a[:,5]/a[:,1])/R,core=a[:,6]/A,h2=a[:,7]/A,h3=a[:,8]/A,jc=a[:,9]/A,b2=a[:,10]/A,E=a[:,11]/a[0,11],export=a[:,12]/a[0,11],energy_err=(a[:,11]+a[:,12])/a[0,11]-1,sbar=a[:,13]/N**3,pbar=a[:,14]/N**3,neutral_kin=a[:,15]/a[0,11],s=a[:,16],s_t=a[:,17],coherent=abs(z/A)**2,fidelity=abs(z)**2/(A*a[:,1]),swt=a[:,20]/a[0,1],ene1=a[:,21]/a[0,11],anisotropy=np.sqrt(a[:,22:25].max(axis=1)/a[:,22:25].min(axis=1))-1,h05=a[:,25]/A,h025=a[:,26]/A,out=a[:,27]/A,ipr=a[:,28]/a[:,1]**2,ek2=a[:,29]/a[0,11],ene2=a[:,30]/a[0,11])
 return cfg,a,y,m,A,B
def score(name):
 cfg,a,y,m,A,B=get(name)
 t=y['t'];z=y['tn']; q=dict(cfg=cfg,A0=A,tB=B,energy0=a[0,11],last=z[-1])
 q['error']=float(max(abs(y['energy_err'])))
 assert np.isfinite(a).all() and np.all(np.diff(t)>0)
 for j,mask in [('all',t>=0),('first',z<=1),('late',z>=max(.6*z[-1],z[-1]-3))]:
  rng=q[j]={}
  for k,u in y.items():
   v=u[mask]
   rng[k]=[v.min(),v.mean(),v.max(),v[-1]]
  if mask.sum()>1:
   f,p=np.polyfit(t[mask],y['phase'][mask],1)
   rng['omega']=-f;rng['detuning']=(m+f)*B
   rng['phase_residual']=np.std(y['phase'][mask]-(f*t[mask]+p))
 print(name,*['%.7g'%x for x in (q['last'],q['all']['h2'][0],q['late']['h2'][1],q['late']['core'][1],q['late']['rms'][1],q['late']['a2'][1],q['late']['j1'][1],q['late']['s'][1],q['late']['coherent'][1],q['late']['fidelity'][1],q['late']['omega'],q['late']['detuning'],q['late']['phase_residual'],q['all']['anisotropy'][2],q['all']['export'][3],q['error'])])
 return q
if __name__=='__main__':
 o={k:score(k)for k in sys.argv[1:]}
 Path('summary.json').write_text(json.dumps(o,indent=2))
