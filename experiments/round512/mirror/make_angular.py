from pathlib import Path
s=Path('evolve.cu').read_text()
s=s.replace('if(k>=m*(2*l+1))return;', 'if(k>=m*(2*l+1))return;').replace('double a=0;for(int c=0;c<25;c++)a+=x[(c*nr+i)*nz+j];','for(int c=0;c<5;c++)dst[k*5+c]=x[(c*nr+i)*nz+j];').replace('dst[k]=a/25.;','')
s=s.replace('int(126/h)+1,l=int(245/h);long chunk=m*(2*l+1);','int(72/h)+1,l=int(72/h);long chunk=5*m*(2*l+1);')
s=s.replace('T-760+1','T+1').replace('t%stride==0&&t/stride>=760','t%stride==0').replace('t/stride-760','t/stride')
Path('angular.cu').write_text(s)
s=Path('run.py').read_text()
s=s[:s.index('def jobs')]+'''def jobs():
 for h,dt in [(2,.05),(2,.1),(1.5,.1)]:
  for D in ([220,260] if dt==.05 else [220]):
   for kind in ['reverse','uniform']:
    yield ('w',D,0,kind,h,dt,1100)
''' +s[s.index('def run('):]
s=s.replace("'./evolve'","'./angular'")
s=s[:s.index(' shell=raw')]+''' from scipy.ndimage import map_coordinates,spline_filter1d
 from scipy.special import roots_legendre,eval_legendre
 W=raw[nout:].reshape(T+1,int(72/h)+1,2*int(72/h)+1,5)@np.exp(4j*np.pi*np.arange(5)/5)
 a=raw[:nout].reshape(T+1,5,5,nz).transpose(0,3,1,2)
 center=a[:,nz//2,0]@np.exp(4j*np.pi*np.arange(5)/5)
 out=dict(center=center,check=np.max(abs(center-W[:,0,W.shape[-1]//2])))
 S=np.concatenate([W[:,6:0:-1,:],W],axis=1)
 R=np.array([20,40,60])[:,None]
 for N in [32,64]:
    u,w=roots_legendre(N)
    u=np.r_[u,1.,0.]
    Y=6+R*np.sqrt(1-u*u)/h
    Z=R*u/h+S.shape[-1]//2
    tt=np.arange(T+1)[:,None,None]
    coord=np.array(np.broadcast_arrays(tt,Y,Z))
    def sample(M):
        return map_coordinates(spline_filter1d(spline_filter1d(spline_filter1d(M,axis=1,order=3),axis=2,order=3),axis=0,order=3),coord,order=3,prefilter=False)
    obs=sample(S.real)+1j*sample(S.imag)
    for ell in [0,2,4,6]:
        out[f'l{ell}_{N}']=obs[:,:,:N]@(w*eval_legendre(ell,u[:N])*(ell+.5))
    out['axis'],out['eq']=obs[:,:,-2],obs[:,:,-1]
''' +s[s.index(' np.savez_compressed'):];Path('angular.py').write_text(s)
