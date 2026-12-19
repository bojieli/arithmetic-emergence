from pathlib import Path
exec(Path('../../round518/breath/fit.py').read_text().split('def compare')[0])
def score(f,method,t,mesh):
 def path(e):
  if mesh=='axial':return Path('../../round'+('536/size/' if method=='native' else '594/static/restCompare/')+f'{f}_rest_{e}_2100_1.5_0.05_70.npz')
  return Path(f'width/size_{f}_{method}_{e}_{mesh}.npz')
 a,b=[np.load(path(e)) for e in [.005,-.005]]
 u,v=[np.log(d['amp'][t]) for d in [a,b]]
 w,z=[abs(np.polyfit(t,d['phase'][t],1)[0]) for d in [a,b]]
 periods,R=np.array([fit(t,q)[:2] for q in [u,v,u-v]]).T
 return periods,np.array([w,z,(w+z)/2]),R
if __name__=='__main__':
 import sys
 for mesh in sys.argv[1:] or ['1_0.05_1221','0.5_0.025_450']:
  for f in ['mixed','pure']:
   for start in [200,400]:
    t=np.arange(start,2051)
    try:(p,w,R),(q,z,S)=[score(f,method,t,mesh) for method in ('native','equil')]
    except FileNotFoundError:continue
    print(mesh,f,start,'native',p.round(3),'new',q.round(3),'ratios',np.round([p[-1]*w[-1],q[-1]*z[-1]],5),'shiftPct',(100*(q*z/(p*w)-1)).round(5),'r2',np.round([R[-1],S[-1]],4))
