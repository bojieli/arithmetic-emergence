from check import *
src=Path('local.cpp').read_text().replace('l%lround(.125/dt)','l%lround(.0625/dt)')
Path('dense.cpp').write_text(src)
subprocess.run(['clang++','-O3','-std=c++17','-ffast-math','-mcpu=native','dense.cpp','-o','dense'],check=True)
def launch(k):
 j,a,m,b,r,K,c,W=k
 Q=np.frombuffer(subprocess.check_output(['./dense',str(2.**-j),*map(str,k[1:])]),dtype=float).reshape(-1,12)
 assert max(abs(Q[::2,1]-np.load(path(*k))['q'][:,1]))<1e-12
 return (K,m,c),Q[:,1]+1j*Q[:,2]
with ThreadPoolExecutor(4) as pool:
 d=dict(pool.map(launch,[k for k in tasks() if k[:2]==(4,1) and k[-1]==12]))
z=[]
for K in [1,2]:
 for name,(i,k) in codes.items():
  z.append(dict(K=K,case=name,**stats(d[K,0,i],d[K,1,k],np.arange(961)/16)))
save('cadence',z)
