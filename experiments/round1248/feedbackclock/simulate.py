from pathlib import Path
old=Path('../../round1244/cycle')
release=Path('../../round1247/release')
orig=(old/'simulate.py').read_text().split("if __name__")[0]
exec(orig.replace("'./shell'","exe").replace('16,.08,1,1,file.name','16,.08,2,0,file.name'))
if __name__=='__main__':
 Path('data').mkdir(exist_ok=True)
 s=(release/'feedback.cpp').read_text().replace('double r=i*h,F=', 'double shift=0,rate=0,r=i*h,F=').replace('%lf%lf%lf%lf%lf",&F,&G,&phi,&w,&v)!=5','%lf%lf%lf%lf%lf%lf%lf",&F,&G,&phi,&w,&v,&shift,&rate)!=7').replace('(mean!=0)*phi+F','(mean!=0)*phi+shift+F').replace('r*(w*F','r*(rate+w*F')
 s=s.replace('bg[i]+=u[25*i+j]/25;', '{bg[i]+=u[25*i+j]/25;vel[i]+=p[25*i+j]/25;}')
 cycle=(old/'shell.cpp').read_text()
 s=s.replace(next(l for l in s.splitlines() if 'puts("t,total' in l),next(l for l in cycle.splitlines() if 'puts("t,total' in l))
 s=s[:s.index(' printf(')]+cycle[cycle.index(' printf('):].replace('mu/25/h','bg[1]/h')
 assert 'vel[i]+=p' in s and '!=7' in s and 'rate+w*F' in s and 'shift+F' in s and 'bg[1]/h' in s
 with tempfile.TemporaryDirectory(dir='.') as root:
  path=Path(root)/'shell.cpp';path.write_text(s)
  exe=Path(root)/'shell'
  subprocess.run(['clang++','-std=c++17','-O3','-ffast-math','-mcpu=native','-I',src,path,'-o',exe],check=True)
  with ThreadPoolExecutor(4) as p:list(p.map(solve,[(h,d,k,b) for h,d in [(1,4),(.5,4),(1,8)] for k in ['ground','gauss'] for b in [0,.02,-.02]]))
