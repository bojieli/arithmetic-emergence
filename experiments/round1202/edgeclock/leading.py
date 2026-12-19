import numpy as np,subprocess,csv
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
src=Path('clock.cpp').read_text().replace('fwrite(rr,8,12,stdout);','for(auto ptr:{&x,&u,&y,&p})fwrite(ptr->data(),8,N,stdout);').replace('l%lround(.25/dt)','l%lround(1./dt)').replace('fwrite(x.data(),8,N,stdout);fwrite(u.data(),8,N,stdout);','')
Path('leading.cpp').write_text(src)
subprocess.run(['clang++','-O3','-ffast-math','-mcpu=native','-std=c++17','leading.cpp','-o','leading'],check=True)
def field(j,b,m):
 h=2.**(-j)
 return np.frombuffer(subprocess.check_output(['./leading',str(h),'1',str(m),str(b),'8']),dtype=float).reshape(61,4,5,-1)
def norm(x,h):return np.sqrt(h*np.sum(x*x,axis=(1,2))).max()
def runner(j):
 rows=[]
 for m in [0,1]:
  h=2.**(-j);X=field(j,0,m);t=np.arange(61)[:,None,None];om=.8/h
  G=lambda x:(np.roll(x,-1,2)-x)/h
  D=lambda x:(np.roll(x,-1,1)-x)/np.sqrt(8)
  q=D(G(X[:,0])*G(X[:,1]))/om
  for b in [1,2,3]:
   U=field(j,b,m)
   a=q[0]*(b==1)
   dy=U[:,2]-a*np.sin(om*t);dp=U[:,3]+q-a*np.cos(om*t)
   rows.append(dict(h=h,moving=m,mode=b,y=norm(U[:,2],h),p=norm(U[:,3],h),res_y=norm(dy,h),res_p=norm(dp,h),x=norm(U[:,0]-X[:,0],h),u=norm(U[:,1]-X[:,1],h),g=norm(G(U[:,0]-X[:,0]),h)))
 return rows
with ThreadPoolExecutor(2) as pool:
 rows=sum(list(pool.map(runner,[1,2,3,4,5])),[])
with open('leading.csv','w') as f:
 d=csv.DictWriter(f,fieldnames=rows[0]);d.writeheader();d.writerows(rows)
