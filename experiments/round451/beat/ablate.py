from pathlib import Path
s=Path('rad.py').read_text().replace('for h,dt in [(2,.4),(2,.2),(1,.2),(.5,.1)]:','for skip in [-1,0,2,3]:\n    h,dt=1,.2')
s=s.replace("Path('rad.cpp').write_text",'''U=np.roll(np.eye(5),1,0)
vec=np.linalg.eigh((np.diag(4-2*np.cos(np.arange(5)*2*np.pi/5))-U-U.T)/8)[1]
S=np.arange(5)*2*np.pi/5
rot=np.stack([np.outer(v,z).ravel() for v in vec.T for z in [np.cos(S),np.sin(S)]])*np.sqrt(.4)
raw=raw.replace(' auto force=', 'int skip=atoi(argv[5]); double rot[10][25]='+str(rot.tolist()).replace('[','{').replace(']','}')+'; auto force=')
raw=raw.replace('   for(int j=0;j<B;j++){\\n    int k=o+j;', '''+"'''"+'''
   if(skip>=0) for(int l=2*skip;l<2*skip+2;l++){
    double y=0; for(int j=0;j<B;j++)y+=rot[l][j]*g[j];
    for(int j=0;j<B;j++)g[j]-=y*rot[l][j];
   }
   for(int j=0;j<B;j++){
    int k=o+j;'''+"'''"+''')
code=code.replace('printf("%.8f', '''+"'''"+'''
 for(int l=0;l<5;l++){
    double c=0;
    for(int i=1;i<N;i++) {
     double x=0,y=0,a=0,b=0;
     for(int j=0;j<B;j++){
        x+=rot[2*l][j]*u[i*B+j];y+=rot[2*l+1][j]*u[i*B+j];
        a+=rot[2*l][j]*v[i*B+j];b+=rot[2*l+1][j]*v[i*B+j];
     }
     c+=(x*b-y*a)*.5;
    }
    printf("%.10g ",c*4*M_PI*h/25.);
 }
 printf("%.8f'''+"'''"+''')
Path('rad.cpp').write_text''')
s=s.replace("'in.bin']).splitlines()", "'in.bin',str(skip)]).splitlines()")
s=s[:s.index('    x=out')] + '''
    x=out[:,7:]@rot.T
    np.savez_compressed('cut%s_%s.npz'%(profile,skip),t=out[:,5],Q=out[:,6],q1=out[:,:5],modes=x[:,::2]+1j*x[:,1::2])
    print(profile,skip,out[:,6].min(),out[:,6].max(),flush=True)
'''
exec(s)
