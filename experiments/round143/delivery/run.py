from pathlib import Path
import subprocess as sp,tempfile,json
from concurrent.futures import ThreadPoolExecutor
def source():
 s=Path('wave.cpp').read_text().replace(' int span=20*5*d;', ' int span=21*5*d;')
 s=s.replace('double X=(w-B)*dt','double rad=atof(argv[11]),X=(w-B)*dt').replace('abs(Y)<18','abs(Y)<rad').replace('tau*Y/72','tau*Y/(4*rad)').replace('tau/72*sin(tau*Y/36)','tau/(4*rad)*sin(tau*Y/(2*rad))').replace('+18+48*dt','+atof(argv[11])+48*dt').replace('argc>11','argc>12')
 s=s.replace('fir[3]', 'fir[9]').replace('for(int l=0;l<3;l++){','for(int l=0;l<9;l++){').replace('j<8+2*l','j<(l<3?16+2*l:l<6?8+2*(l-3):24+4*(l-6))').replace('m=5*d*(1<<l)','m=5*d*(1<<(l%3))')
 s=s.replace('mode==2?', 'true?').replace('m+(mode==2)','m+1').replace('fir[rad]', 'fir[3*mode+rad]').replace('mode==1?lround(center+4*launch/(c*dt)):loc','lround(center+(mode==0?1.:mode==1?.6:1.6)*launch/(c*dt))')
 return s
def trial(j):
 r=[list(map(float,t.split()))for t in sp.check_output([exe,*map(str,j)],text=True).splitlines()]
 assert len(r)==401 and all(len(x)==66 for x in r)
 return j,r
def run(jobs,name):
 global exe
 with tempfile.TemporaryDirectory()as t:
  exe=t+'/measure'
  sp.run(['c++','-O3','-std=c++17','-x','c++','-','-o',exe],input=source(),text=True,check=True)
  with ThreadPoolExecutor(3)as p:rows=list(p.map(trial,jobs))
 Path(name+'.json').write_text(json.dumps(rows))
if __name__=='__main__':
 jobs=[(8,1,a,b,s,1,g,120,.15,1,R)for R in [19.5,18]for a,b,s,g in [(-1,-1,0,.001),*[(2,i,1,.001)for i in range(-1,5)],(-1,2,1,.001),(-1,-1,1,.001),*[(2,i,1,0)for i in range(5)]]]
 run(jobs,'primary')
