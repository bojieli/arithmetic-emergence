from pathlib import Path
import numpy as np,subprocess
from scipy.special import erf
from concurrent.futures import ThreadPoolExecutor
src=Path('../../round1242/binding')
base=Path('../../round1240/ground')
s=(src/'radial.cpp').read_text()
s=s.replace(' auto kick=', ''' vector<double> bg(n+1),vel(n+1);
 for(int i=1;i<=n;i++)for(int j=0;j<25;j++)bg[i]+=u[25*i+j]/25;
 auto kick=''').replace(' for(int i=1;i<n;i++){\n  double r=i*h,z',''' if(mean==2)for(int i=1;i<n;i++)vel[i]+=d*B*(bg[i+1]+bg[i-1]-2*bg[i])/(h*h);
 for(int i=1;i<n;i++){
  double r=i*h,z''').replace('(full?1+u[b]/r:1)','(full?1+u[b]/r:pow(1+bg[i]/r,2))').replace('auto drift=[&](double d){','auto drift=[&](double d){if(mean==2)for(int i=1;i<n;i++)bg[i]+=d*vel[i];').replace('U+=(l*l+r*r)/64;', 'U+=(l*l+r*r)/64;').replace('  double H=K','  U*=pow(1+bg[i]/r,2);\n  double H=K').replace('mean*phi+F','(mean!=0)*phi+F').replace('mu/25/h);','bg[1]/h);')
assert 'vel[i]+=' in s and s.count('pow(1+bg')==2
Path('release.cpp').write_text(s)
subprocess.run(['clang++','-std=c++17','-O3','-ffast-math','-mcpu=native','-I',src,'release.cpp','-o','release'],check=True)
def go(case):
 k,h,ctl=case
 name=f'{k}_{h}_{ctl}'
 if ctl=='full':path=src/f'{k}_{h}_4_768.csv'
 else:
  path=Path(name+'.csv')
  args=[h,4,768,16,.08,{'vacuum':0,'held':1,'released':2}[ctl],0]
  if k=='ground':
   R,U,F,G=np.loadtxt(base/'profile.txt').T
   w,v,*_=np.loadtxt(base/'params.txt')
   r=h*np.arange(1,int(np.ceil((np.sqrt(.95)*768+86)/h))+1)
   f,g,m=[np.interp(r,R,z) for z in [F,G,U]]
   temp=Path(name+'.txt')
   np.savetxt(temp,np.c_[f,g,-m,w+0*r,v+0*r]);args.append(temp)
  path.write_bytes(subprocess.check_output(['./release',*map(str,args)]))
  if k=='ground':temp.unlink()
 a=np.genfromtxt(path,delimiter=',',names=True)
 r=a['inner']/a['non'][0];q=a['inner']/a['non']
 return [k,h,ctl,r.min(),q.min(),r[-1],q[-1],a['mean'][0],a['mean'][256],a['mean'][-1]]
print('profile,h,control,min_launch,min_current,end_launch,end_current,phi0,phi128,phi768')
with ThreadPoolExecutor(5) as p:
 for row in p.map(go,[(k,h,ctl) for k in ['ground','gauss'] for h in [1,.5] for ctl in ['vacuum','held','released','full']]):print(*row,sep=',')
