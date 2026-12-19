from pathlib import Path
import os,subprocess,sys,json,time
from tempfile import TemporaryDirectory
root=Path.cwd();os.chdir('..');sys.path.insert(0,str(Path.cwd()))
from launch import setup,lam,K,C,angle,previous,tau,cos
src=setup('W',False);os.chdir(root)
def configure(m,d,mode):
    c=dict(src)
    def H(x,curv):return curv*(angle(x+1e-6)-angle(x-1e-6))/1.6e-6
    z=4-c['base']/K if 'base' in c else 4-(c['eigen']-lam(c['q']))/K
    h=H(c['eigen'],50+50*K/(5*z**4-30*z*z+15-10*cos(tau/5)))
    if mode.startswith('adapt'):
        q=c['q'];a=lam(q);p=previous(a).conjugate()
        c.update(cell=[[1.,0.]]*5,prev=[p.real,p.imag],speed=.2*(angle(lam(q+1e-5))-angle(lam(q-1e-5)))/1.6e-5,eigen=a)
        if mode=='adapt_both':h=H(a,50+2*K)
    N=m*m/(tau*.2*h)
    c.update(m=m,d=d,mode=mode,N=N,curvature=h)
    return c
cases=[(500,5,'twist'),(500,5,'fixed'),(500,5,'adapt_launch'),(500,5,'adapt_both'),(500,4,'twist'),(700,7,'twist'),(800,5,'twist')]
if __name__=='__main__':
  src1=Path('../spectral.cpp').read_text().split('struct State')[0]+Path('echo.cpp').read_text()
  with TemporaryDirectory() as td:
    p=Path(td)/'code.cpp';p.write_text(src1)
    exe=td+'/compute'
    subprocess.run(['c++','-std=c++17','-O3',str(p),'-o',exe],check=True)
    for m,d,mode in cases:
        c=configure(m,d,mode)
        seq=[m,d,int(mode=='twist'),c['N'],c['q'],c['speed'],9.5,*c['prev'],*[x for r in c['cell'] for x in r]]
        name=f'{m}_{d}_{mode}';t=time.monotonic()
        out=subprocess.check_output([exe],input=' '.join(map(str,seq))+'\n',text=True)
        Path(name+'.txt').write_text(out);Path(name+'.json').write_text(json.dumps(c,indent=1)+'\n')
        print(name,c['N'],time.monotonic()-t,flush=True)
