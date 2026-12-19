import run as m
from run import *
def wide():
 s=source().replace('nt=40*d','nt=120*d').replace('wave=.22','wave=.15')
 s=s.replace('double X=(w-B)*dt;auto l=shape(X+5,2.5),m=shape(X-5,2.5),s=shape(X,2);','''double X=(w-B)*dt,om=hypot(omega,c*wave),vel=c2*wave/om,Y=X+vel*18/c;
  if(abs(vel*18/c)+8+2.5>=18)abort();
  auto l=shape(X+18,2.5),m=shape(X-18,2.5);
  double f=abs(Y)<8?pow(cos(tau*Y/32),2):0,df=abs(Y)<8?-tau/32*sin(tau*Y/16):0;''')
 return s.replace('Z probe=ca*s.first*psi[ii(i,mod(w-B))]*polar(1.,wave*X);','Z base=ca*psi[ii(i,mod(w-B))]*polar(1.,wave*Y),probe=f*base;').replace('hypot(omega,c*wave)*probe.imag()','om*probe.imag()-vel*df*base.real()')
def trial(j):
 r=[list(map(float,t.split()))for t in sp.check_output([m.exe,*map(str,j)],text=True).splitlines()]
 assert len(r)==241 and all(len(t)==19 for t in r)
 return j,r
def runjobs(jobs,name):
 with tempfile.TemporaryDirectory()as td:
  m.exe=td+'/test'
  sp.run(['c++','-O3','-std=c++17','-I../../round131/travel','-x','c++','-','-o',m.exe],input=wide(),text=True,check=True)
  with ThreadPoolExecutor(4)as pool:res=list(pool.map(trial,jobs))
 Path(name+'.json').write_text(json.dumps(res))
if __name__=='__main__':
 jobs=[(8,1,a,b,s,1,.001,80,.15)for s in [0,1,-1]for a,b in [(2,i)for i in range(-1,5)]+[(-1,-1),(-1,2)]]
 jobs+=[(8,1,2,b,1,1,0,80,.15)for b in range(5)]
 runjobs(jobs,'wide')
