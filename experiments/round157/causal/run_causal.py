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
extra="""
  static vector<vector<Z>> memory(45);
  int now=tick/4;
  memory[now%45]=R;
  Z tot[4]{};
  for(int j=0;j<=160;j++){
    for(int offset=-j;offset<=j;offset+=max(1,2*j)){
      int site=loc+offset, delay=ceil(abs(site-center)*dt/(.1*c));
      if(now<50)continue;
      if(delay+1>=45 || abs(site-center)*dt>.1*c*delay+1e-12)abort();
      Z past=memory[(now-delay)%45][site],earlier=memory[(now-delay-1)%45][site];
      tot[0]+=R[site];tot[1]+=past*polar(1.,-omega*.1*delay);
      tot[2]+=past;tot[3]+=earlier*polar(1.,-omega*.1*(delay+1));
    }
    if(j==20||j==40||j==80||j==100||j==120||j==140||j==160)
      for(auto z:tot)cout<<" "<<arg(z)<<" "<<abs(z)/(2*j+1);
  }
"""
s=s.replace('<<minimum<<endl;', '<<minimum;'+extra+'cout<<endl;')
m.source=lambda:s
def trial(j):
 r=[list(map(float,t.split()))for t in m.sp.check_output([m.exe,*map(str,j)],text=True).splitlines()]
 assert len(r)==401 and all(len(x)==122 for x in r)
 return j,r
m.trial=trial
jobs=[(8,1,-1,b,1,1,.032,120,.15,1,19.5,k,.5,1.5)for k in [0,.05,-.05,.10,-.10]for b in ([-1,4] if k else [-1])]
m.run(jobs,str(here/'data'))
