from pathlib import Path
import subprocess,base64,json
s=Path('equilibrium.cu').read_text()
cpp='#include <bits/stdc++.h>\nusing namespace std; constexpr double B=.95;\n'+next(x for x in Path('graph.h').read_text().splitlines() if x.startswith('constexpr double m0='))+'\n'+s[s.index('int main('):s.index(' double *a,*v;')].replace('ceil((sqrt(B)*T+86*s)/h)','ceil(200/h)')+'''
 for(auto a:{&x,&p})fwrite(a->data(),8,a->size(),stdout);
}
'''
remote='cpp='+repr(cpp)+'\nbasis='+repr(Path('basis.txt').read_text())+'\n'+'''
import tempfile,subprocess,json,numpy as np
from pathlib import Path
with tempfile.TemporaryDirectory() as d:
 root=Path(d)
 for f in ['params.txt','profile.txt','carriers.txt']:(root/f).symlink_to(Path(f).absolute())
 (root/'basis.txt').write_text(basis)
 subprocess.run(['g++','-std=c++17','-O3','-x','c++','-','-o','fixture'],input=cpp.encode(),cwd=d,check=True)
 M=np.loadtxt('carriers.txt').reshape(8,4,125)[3]
 for h in (1,.5):
  for seed in range(3201,3209):
   raw=subprocess.check_output(['./fixture','1.25',str(h),'.125','3','32',str(seed)],cwd=d,stderr=subprocess.PIPE)
   x,p=np.frombuffer(raw,dtype='<f8').reshape(2,5,-1,125)
   assert np.array_equal(x[1:3],x[3:5])
   delta=(p[1::2,1]-p[2::2,1])@M.T/(250*h)
   assert abs(delta[1]-delta[0]*[-1,1,-1,1]).max()<1e-12
   K=(p*p).sum(axis=(1,2))*h/250
   def fft(a):return np.fft.fft(a[:,1:-1].reshape(5,-1,5),axis=2)[:,:,1:3]/5
   Q=((fft(x)*fft(p).conj()).imag*[1,2]).sum(axis=(1,2))*h/25
   de=abs(K[1:3]-K[3:5]).max()
   dq=abs(Q[1]-Q[2]-Q[3]+Q[4])/2
   assert max(de,dq)<1e-12
   tag=f'1.25_{h}_0.125_3_32_{seed}.raw'
   if Path(tag).exists():
    a=np.memmap(tag,mode='r',dtype='<f8',shape=(60001,5,389))
    assert abs(Q[:3]-a[0,:3,4]).max()<1e-10
    assert abs(p[:3,1]@M.T/(125*h)-a[0,:3,384:388]).max()<1e-12
   print(h,seed,de,dq,np.linalg.norm(delta[0,::2]))
'''
subprocess.run(['mier-connect','ssh','cloudml','--','cd /dev/shm/ae1429 && echo '+base64.b64encode(remote.encode()).decode()+' | base64 -d | OPENBLAS_NUM_THREADS=1 python3'],check=True)
