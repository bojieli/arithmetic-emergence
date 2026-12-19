from pathlib import Path
src=Path('rad.py').read_text()
start=src.index("code=r'''")
end=src.index("Path('rad.cpp')")
src=src[:start]+"""raw=raw.replace('.8*cos(2*M_PI','.8*cos(4*M_PI')
code=r'''
 if(t%lround(.4/dt)==0){
 double I=0,Q=0;
 for(int k=B;k<N*B;k+=5){
    for(int j=0;j<5;j++){
     double A=0,C=0;
     for(int q=0;q<5;q++){
       A+=sin(2*M_PI*(j-q)/5)*u[k+q];
       C+=sin(4*M_PI*(j-q)/5)*u[k+q];
     }
     I+=v[k+j]*(.4*C-.8*A);
     Q+=v[k+j]*(.4*C+.2*A);
    }
 }
 printf("%.8f %.15g %.15g\\n",t*dt,Q*4*M_PI*h/25.,I*4*M_PI*h/25.);
 }
'''
"""+src[end:]
src=src.replace('for h,dt in [(2,.4),(2,.2),(1,.2),(.5,.1)]:','for h,dt in [(1,.2),(1,.1),(.5,.1)]:')
src=src[:src.index('    out=np')] + '''
    for mode in [0,1]:
        out=np.loadtxt(subprocess.check_output(['./rad',str(h),str(dt),str(mode),'in.bin']).splitlines())
        np.savez_compressed(f"r{profile}_{h}_{dt}_{mode}.npz",t=out[:,0],Q=out[:,1],I=out[:,2])
        print(profile,h,dt,mode,np.ptp(out[:,1]),np.ptp(out[:,2]),flush=True)
'''
exec(src)
