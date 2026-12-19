from pathlib import Path
import numpy as np,subprocess
raw=Path('evolve.cpp').read_text().replace('1100/h','1600/h').replace('800/dt','1200/dt')
code=r'''
 double tot=0;
 static double S[5];
 if(!t)for(int j=0;j<5;j++)S[j]=.2*sin(2*M_PI*j/5)+.4*sin(4*M_PI*j/5);
 for(int k=B;k<N*B;k+=5){
    for(int j=0;j<5;j++){
     double A=0;for(int q=0;q<5;q++)A+=S[(j-q+5)%5]*u[k+q];
     tot+=v[k+j]*A;
    }
 }
 printf("%.8f %.12g",t*dt,tot*4*M_PI*h/25.);
 for(int j=0;j<25;j++)printf(" %.10g",u[B*lround(4/h)+j]/4);
 printf("\n");
'''
Path('rad.cpp').write_text(raw[:raw.index('  if(t%')]+code+raw[raw.index('  for(int k=B;k<N*B;k++){v'):])
subprocess.run('g++ -O3 -march=native rad.cpp -o rad',shell=True,check=True)
for profile in ['1.0','1.2','w0.391000','w0.388200']:
 d=np.load('sol'+profile+'.npz')
 for h,dt in [(2,.4),(2,.2),(1,.2),(.5,.1)]:
    r=np.arange(round(1600/h)+2)*h
    Y=np.array([np.interp(r,d['r'],v-1) for v in d['Y']])*np.minimum(1,300/np.maximum(r,1))
    u=np.array([np.interp(r,d['r'],v) for v in d['u']])
    angle=np.arange(5)*4*np.pi/5
    q=Y.T[:,:,None]+2**.5*u.T[:,:,None]*np.cos(angle)
    p=2**.5*d['w']*u.T[:,:,None]*np.sin(angle)
    with open('in.bin','wb') as f:
        for a in [d['w'],d['E'],q,p]:a.tofile(f)
    out=np.loadtxt(subprocess.check_output(['./rad',str(h),str(dt),'0','in.bin']).splitlines())
    x=out[:,2:].reshape(-1,5,5)
    modes=[]
    for k in (1,2):
        U=np.roll(np.eye(5),1,0)
        vec=np.linalg.eigh((np.diag(4-2*np.cos(np.arange(5)*k*2*np.pi/5))-U-U.T)/8)[1][:,0]
        modes.append((x@np.exp(2j*np.pi*np.arange(5)*k/5))@vec)
    np.savez_compressed('obs%s_%s_%s.npz'%(profile,h,dt),t=out[:,0],Q=out[:,1],modes=modes)
    print(profile,h,dt,out[0,1],out[:,1].min(),out[:,1].max(),flush=True)
