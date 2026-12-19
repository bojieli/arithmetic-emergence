from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import subprocess,numpy as np
s=Path('nl.cpp').read_text()
s=s.replace('if(t%int(round(2/dt))==0){','''if(t%int(round(.4/dt))==0){
  int k=round(100/h);
  double h1[2]={0,0},h2[2]={0,0},flux=0;
  for(int c=0;c<M;c++){
     auto u=x[c];double dx=(u[k-2]+8*(u[k+1]-u[k-1])-u[k+2])/(12*h)-u[k]*ir[k];
     flux-=v[c][k]*dx;
     cout<<setprecision(12)<<v[c][k]<<" "<<dx<<" ";
  }
  cout<<endl;
 }
 if(false){''')
Path('probe.cpp').write_text(s)
subprocess.run('g++ -O3 -march=native -ffast-math probe.cpp -o probe',shell=True,check=True)
def run(job):
    w,dt,h=job
    name=f'p{w}_{dt}_{h}'
    cmd=['./probe',f'u{w}_0_0.05_1.bin','y','orig','0',str(dt),str(h),'6000','300','1']
    y=np.loadtxt(subprocess.check_output(cmd).splitlines(),skiprows=1).reshape(-1,25,5,2)
    t=np.arange(len(y))*.4
    Z=np.fft.fft(y,axis=2)/5
    out=[]
    for start in [1000,2000]:
        q=t>=start;W=np.hanning(q.sum());W/=W.sum()
        P=[]
        for j in range(1,5):
            A=np.einsum('t,txp->xp',W*np.exp(1j*j*w*t[q]),Z[q,:,(2*j)%5,:])
            P.append(-8*np.pi/25*np.real(np.vdot(A[:,0],A[:,1])))
        F=np.einsum('t,txy,txy->',W,y[q,:,:,0],y[q,:,:,1])*(-4*np.pi/125)
        out.append([start,F,*P])
    print(name,out,flush=True)
if __name__=='__main__':
    with ThreadPoolExecutor(2) as p:list(p.map(run,[(.394591845,.05,1),(.394591845,.025,1),(.412,.05,1),(.407,.05,1),(.414,.05,1)]))
