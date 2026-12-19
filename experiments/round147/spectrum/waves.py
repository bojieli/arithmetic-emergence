import os,sys
from pathlib import Path
here=Path.cwd()
os.chdir('../../round143/delivery')
sys.path.insert(0,'.')
import run as m
s=m.source().replace('argc>12','argc>14')
s=s.replace(' array<array<int,4>,125> links;', ''' int kind=atoi(argv[12]);double phi=atof(argv[13]);
 if(kind>0){
    double ss=0;
    auto noise=[&](int w,int i){
     double t=delta*mod(w-B);
     if(kind==1)return cos(t+phi);
     if(kind==2)return cos(t+phi+delta*(i%5));
     return real(psi[ii(i,mod(w-B))]*polar(1.,phi+(kind-3)*t));
    };
    for(int w=range;w<L+range;w++)for(int i=0;i<125;i++){ double f=noise(w,i);ss+=f*f; }
    double gain=1e-11/e/sqrt(ss/(125.*L));
    for(int w=range;w<L+range;w++)for(int i=0;i<125;i++)u[w][i]+=gain*noise(w,i);
 }
 array<array<int,4>,125> links;''')
m.source=lambda:s
from math import pi
jobs=[(8,1,2,2,1,1,g,120,.15,1,19.5,i,p)for i in range(1,6)for p in (0,pi/3)for g in [0,.001,.032]]
jobs+=[(8,1,a,a,t,1,g,120,.15,1,19.5,0,0)for a,t in [(-1,0),(2,1)]for g in [0,.001,.032]]
m.run(jobs,str(here/'waves'))
