from pathlib import Path
import sys,os
folder=Path.cwd()
os.chdir('../../round143/delivery')
sys.path.insert(0,'.')
import run as m
s=m.source().replace('argc>12','argc>14').replace(' array<array<int,4>,125> links;', ''' double noise=atof(argv[12]);
 unsigned long long seed=atoi(argv[13]);
 for(int j=range;j<L+range;j++)for(double &x:u[j]){
    unsigned long long t=(seed+=0x9e3779b97f4a7c15ULL);
    t=(t^(t>>30))*0xbf58476d1ce4e5b9ULL;
    t=(t^(t>>27))*0x94d049bb133111ebULL;
    x+=((t^(t>>31))>>63?noise:-noise)/e;
 }
 array<array<int,4>,125> links;''')
assert 'noise=atof' in s
m.source=lambda:s
jobs=[(8,1,a,a,1,1,g,120,.15,1,19.5,noise,seed)for noise in [1e-15,1e-13,1e-11]for seed in [1729,7919,2027]for a,g in [(2,.001),(2,0),(-1,.001)]]
m.run(jobs,str(folder/'noise'))
