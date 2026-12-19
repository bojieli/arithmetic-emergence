from measure import *
import subprocess
from concurrent.futures import ThreadPoolExecutor
def ablation():
 L=np.zeros((25,25),complex)
 for j in range(5):
  if j==0:
   e=(1-np.cos(tau*np.arange(5)/5))/4
   order=np.arange(5)
  else:
   e=np.linalg.eigvalsh((np.diag(4-2*np.cos(tau*j*np.arange(5)/5))-s-s.T)/8)
   order=np.array([0,1,-1,2,-2])*(1 if j<3 else -1)
  for k,ev in zip(order,e):
   f=np.exp(1j*tau*(x*k+z*j)/5)
   L+=ev*np.outer(f,f.conj())/25
 assert max(abs(L.imag.ravel()))<1e-13
 L=L.real
 assert max(abs(np.linalg.eigvalsh(L)-eig))<1e-13
 assert max(abs(np.sum(L,axis=1)))<1e-13
 return L
tau=np.pi*2
folder=root.parent
def setup():
 he=(folder/'graph.h').read_text()
 body=(folder/'branch.cpp').read_text()
 for k in ['native','commute']:
  header=he
  code=body
  if k=='commute':
   L=ablation()
   print('commuting max offdiag',np.max(L-np.diag(np.diag(L))))
   for sym in ['r1','i1']:
    w=np.exp(1j*tau*z/5)
    vec=w.real if sym=='r1' else w.imag
    idx=header.index('constexpr double '+sym+'[25]={')
    header=header[:header.index('{',idx)+1]+','.join(map(str,vec))+header[header.index('}',idx):]
   header+='\nconstexpr double L[625]={'+','.join(map(str,L.ravel()))+'};\n'
   code=code.replace('p[b]+=d*(lap+(full?1+u[b]/r:1)*(z[nx[j]]+z[px[j]]+z[ny[j]]+z[py[j]]-4*z[j])/16);','double v=0;for(int h=0;h<25;h++)v+=L[25*j+h]*z[h];p[b]+=d*(lap-(1+u[b]/r)*v*.5);')
   code=code.replace('double l=q[nx[j]]-q[j],b=q[ny[j]]-q[j];U+=(l*l+b*b)/64;', 'for(int h=0;h<25;h++)U+=q[j]*::L[25*j+h]*q[h]/8;')
   assert 'v+=L' in code and 'q[j]*::L' in code
  code=code.replace('"graph.h"',f'"{k}.h"')
  Path(k+'.h').write_text(header);Path(k+'.cpp').write_text(code)
  subprocess.run(['clang++','-O3','-ffast-math','-mcpu=native','-std=c++17',k+'.cpp','-o',k],check=True)
def run(arg):
 variant,kind,h,d,T=arg
 target=Path('_'.join(map(str,arg))+'.csv')
 if target.exists():return
 w=np.loadtxt('../../round1240/ground/params.txt')[:2] if kind=='ground' else m
 r,A,G,U,_=profiles(kind,h)
 x=h*np.arange(1,int(np.ceil((np.sqrt(.95)*T+86)/h))+1)
 ga=np.interp(x,r,G,right=0) if variant!='solo' else x*0
 u=np.interp(x,r,U)
 u[x>224]=U[-1]*r[-1]/x[x>224]
 data=np.c_[np.interp(x,r,A,right=0),ga,-u,w[0]+x*0,w[1]+x*0]
 tmp=target.with_suffix('.txt')
 np.savetxt(tmp,data)
 exe='commute' if variant=='commute' else 'native'
 val=subprocess.check_output(['./'+exe,*map(str,[h,d,T,16,.08,1,1,tmp])])
 tmp.unlink()
 target.write_bytes(val)
 print(target,flush=True)
if __name__=='__main__':
 setup()
 cases=[(k,j,1,4,3072) for k in ['commute','solo','native'] for j in ['ground','gauss']]
 with ThreadPoolExecutor(3) as pool:list(pool.map(run,cases))
