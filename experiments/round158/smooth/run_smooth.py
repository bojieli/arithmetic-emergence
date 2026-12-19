import os,sys
from pathlib import Path
here=Path.cwd()
os.chdir('../../round143/delivery')
sys.path.insert(0,'.')
import run as m
s=m.source().replace('argc>12','argc>13').replace('wave=.10*sign','wave=atof(argv[12])')
s=s.replace('int span=21*5*d;', 'int span=833; if(abs(center-B)+span+2>=27.5/dt || span*dt<19.5+48*dt+dt)abort();')
assert 'span=833' in s
assert 'A=3.0*(' in s and 'D=3.0*(' in s
s=s.replace('A=3.0*(','A=3.0*atof(argv[13])*(').replace('D=3.0*(','D=3.0*atof(argv[14])*(').replace('argc>13','argc>15')
import json
archive=json.loads((here/'../../round153/direction/data.json').read_text())
speeds=[-.05,.05,-.1,.1]
paths=[next([x[4]for x in r]for j,r in archive if j[-3]==k and j[2:4]==[-1,-1]) for k in speeds]+[[0.]*401]
s='static const double ctrl[5][401]='+json.dumps(paths).replace('[','{').replace(']','}')+';\n'+s
extra="""
  static vector<vector<Z>> memory(45);
  int now=tick/4;
  memory[now%45]=R;
  for(double pos:{xpos,ctrl[atoi(argv[15])][now]}){
    double mid=L/2+pos/dt;
    Z tot[2][4]{};double Wt[2]{};
    for(int site=floor(mid)-161;site<=floor(mid)+162;++site){
      double dist=abs(site-mid)*dt;
      double wt[2]={min(1.,max(0.,(4-dist)/dt+.5)),dist<4?pow(cos(tau*dist/16),2):0};
      if(now<50||wt[0]<=0)continue;
      double lag=dist/(.1*c);
      int delay=ceil(lag);
      if(delay>37 || dist>.1*c*delay+1e-12)abort();
      Z past=memory[(now-delay)%45][site]*polar(1.,-omega*.1*delay);
      Z earlier=memory[(now-delay-1)%45][site]*polar(1.,-omega*.1*(delay+1));
      Z obs[4]={R[site],past,past+(delay-lag)*(past-earlier),memory[(now-37)%45][site]*polar(1.,-omega*3.7)};
      for(int w=0;w<2;w++){
        Wt[w]+=wt[w];
        for(int m=0;m<4;m++)tot[w][m]+=wt[w]*obs[m];
      }
    }
    if(now>=50&&abs(Wt[0]-320)>1e-8)abort();
    for(int w=0;w<2;w++)for(auto z:tot[w])cout<<" "<<arg(z)<<" "<<abs(z)/max(1.,Wt[w]);
  }
"""
s=s.replace('<<minimum<<endl;', '<<minimum;'+extra+'cout<<endl;').replace('argc>15','argc>16')
assert extra in s
m.source=lambda:s
def trial(j):
 r=[list(map(float,t.split()))for t in m.sp.check_output([m.exe,*map(str,j)],text=True).splitlines()]
 assert len(r)==401 and all(len(x)==98 for x in r)
 return j,r
m.trial=trial
jobs=[(8,1,-1,b,1,1,.032,120,.15,1,19.5,k,.5,1.5,i)for i,k in enumerate(speeds+[0]) for b in ([-1,4] if k else [-1])]
m.run(jobs,str(here/'data'))
