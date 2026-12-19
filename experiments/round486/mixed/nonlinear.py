from pathlib import Path
import numpy as np,subprocess
from concurrent.futures import ThreadPoolExecutor
s=Path('test.cpp').read_text().replace('[4002][25]','[4002][125]').replace('U[5*i+q]','U[5*(5*i+j)+q]').replace('U[i*5+z]','U[c]').replace('pre[1][rr][i*5+z]','pre[1][rr][c]')
s=s.replace('double core=0', 'double E=0,F=0; double core=0')
s=s.replace('double amp=', '''if(r[k]<=100){
 auto u=x[c];
 double dx=((k==1?-u[k]:u[k-2])+8*(u[k+1]-u[k-1])-u[k+2])/(12*h)-u[k]*ir[k];
 double den=.5*(dx*dx+v[c][k]*v[c][k])-.25*(u[k]+r[k])*g[c][k];
 E+=den*((r[k]==100)?1:k%2?4:2)/3;
 if(r[k]==100) F-=dx*v[c][k];
 }
 double amp=''').replace('sqrt(base*h/M)<<endl','sqrt(base*h/M)<<" "<<E*4*M_PI*h/M<<" "<<F*4*M_PI/M<<endl')
Path('nl.cpp').write_text(s)
subprocess.run('g++ -O3 -ffast-math -march=native nl.cpp -o nl',shell=True,check=True)
def run(job):
    w,eps,dt,h=job
    name=f'u{w}_{eps}_{dt}_{h}'
    d=np.load(f'm{w}_0.5_500.0_4_0.npz')
    np.stack([d['X']-1,d['P']]).tofile(name+'.bin')
    with open(name+'.txt','w') as f:subprocess.run(['./nl',name+'.bin','y','orig',str(eps),str(dt),str(h),'12000','300','1'],stdout=f,check=True)
    print(name,flush=True)
if __name__=='__main__':
    jobs=[(w,eps,.05,1) for w in [.394591845,.407,.412,.414] for eps in [0,.01]]
    jobs+=[(.394591845,0,.025,1),(.394591845,0,.05,.5),(.394591845,.05,.05,1),(.407,.05,.05,1)]
    with ThreadPoolExecutor(6) as p:list(p.map(run,jobs))
