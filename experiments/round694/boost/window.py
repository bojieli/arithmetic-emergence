from pathlib import Path
from subprocess import Popen
import numpy as np
from concurrent.futures import ThreadPoolExecutor
s=Path('../../round686/charge/modified.cpp').read_text()
s=s.replace('s[4]+=chi*R*p;s[5]+=d*R*dr;','s[4]+=d*R*(en-2*v);s[5]+=d*u*dr;')
s=s.replace('s[6]+=d*j;s[7]-=d*u;', 's[6]+=chi*(p*p+dr*dr/3);s[7]+=chi*dr*dr;')
s=s.replace('it*dt>=30000','(it*dt>=30000||it*dt<=3000)')
Path('window.cpp').write_text(s)
from subprocess import run
run(['clang++','-O3','-ffast-math','-march=native','-std=c++17','window.cpp','-o','window'],check=True)
def probe(job):
 name,h,dt=job
 m=run(['./window',str(h),str(dt),'40000',name+'.bin'],capture_output=True,check=True)
 import io
 d=np.loadtxt(io.BytesIO(m.stdout),skiprows=1)
 out=[]
 for r in [80,120,160]:
    for a,b in [(100,500),(500,1500),(1500,3000),(30000,40000)]:
        t,_,E,S,D,H,Hp,Hy,K,G,U,L,minimum=d[(d[:,1]==r)&(d[:,0]>=a)&(d[:,0]<=b)].T
        assert t[0]==a and t[-1]==b
        avg=lambda x:np.trapezoid(x,t)/(b-a)
        M=avg(E)
        s,i,k=avg(S),M+avg(Hp)/3,avg(K)
        tp=avg(L)*dt**2/8
        end=(D[-1]-D[0])/(b-a)
        out.append([name,h,dt,r,a,b,M,s,i,k,1e6*(s-i)/M,1e6*(s-i-tp)/M,-1e6*end/M,-1e6*avg(4*Hp/3+Hy)/M,1e6*(avg(S+H-E)+end-tp)/M])
 return out
if __name__=='__main__':
 print('name h dt r a b E S I K ppm S−I corrected end stress residual')
 with ThreadPoolExecutor(3) as pool:
    for out in pool.map(probe,[(name,h,dt) for name in ['sel','rnd'] for h,dt in [(4,.25),(2,.125)]]):
        for row in out:print(*row,flush=True)
