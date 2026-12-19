from ctrl import *
if __name__=='__main__':
 code=Path('native.cpp').read_text()
 idx=code.index(' double E=0');end=code.index(' };\n double k=',idx)
 code=code[:idx]+'''  for(int i=1;i<=48;i++){
    double vals[9]={};
    for(int j=0;j<25;j++){
     int b=i*25+j;
     vals[0]+=u[b];
     int a=1;
     for(auto w:{r0,i0,r1,i1}){
      vals[a++]+=u[b]*w[j];vals[a++]+=p[b]*w[j];
     }
    }
    for(double v:vals)printf(" %.9g",v/(25*i*h));
   }
   puts("");
''' + code[end:]
 Path('track.cpp').write_text(code)
 subprocess.run(['clang++','-O3','-ffast-math','-mcpu=native','-std=c++17','track.cpp','-o','track'],check=True)
 def track(kind):
  T=3072
  r,A,G,U,w=profiles(kind,1.)
  x=np.arange(1,int(np.ceil((np.sqrt(.95)*T+86)))+1)
  u=np.interp(x,r,U)
  u[x>224]=U[-1]*r[-1]/x[x>224]
  path=Path('track'+kind+'.tmp')
  np.savetxt(path,np.c_[np.interp(x,r,A,right=0),np.interp(x,r,G,right=0),-u,w[0]+x*0,w[1]+x*0])
  tmp=subprocess.check_output(['./track','1','4','3072','16','.08','1','1',str(path)])
  path.unlink()
  v=np.loadtxt(tmp.splitlines()[1:]).reshape(-1,48,9)
  t=np.arange(len(v))/2
  z=np.empty((len(t),48,2),complex)
  for j in range(2):
   s=v[:,:,1+4*j:5+4*j]
   a=s[:,:,0]+1j*s[:,:,1]/m[j];b=s[:,:,2]+1j*s[:,:,3]/m[j]
   z[:,:,j]=np.sqrt(2*(abs(a)**2+abs(b)**2))
  idx=np.arange(0,len(t),64)
  y=np.concatenate([v[:,:,0:1],z.real],axis=2)
  sm=uniform_filter1d(y,129,axis=0)[idx]
  np.savez_compressed(kind+'.npz',t=t[idx],profiles=sm)
 with ThreadPoolExecutor(2) as pool:list(pool.map(track,['ground','gauss']))
