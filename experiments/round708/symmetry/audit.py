from pathlib import Path
import sys
sys.path.insert(0,'../../round705/split')
from run import *
src=Path('../../round705/split/test.cpp').read_text().replace(' int end=', ' double lower=1,upper=1,ratio=1.; int end=')
src=src.replace('  if(it==0&&width<0)','''  for(int i=0;i<n-2;i++){
   double lo=1.e20,ss=0;
   for(int j=0;j<C;j++){
     const double *x=u.data()+n*j;
     double X=1+(i?x[i]/(i*h):(1.5*x[1]-.3*x[2]+x[3]/30)/h);
     lo=min(lo,X);upper=max(upper,X);
     ss+=X*X/C;
   }
   lower=min(lo,lower);ratio=min(ratio,lo/sqrt(ss));
  }
  if(it==0&&width<0)''').replace('  u.swap(v); d.swap(e);','  u.swap(v); d.swap(e);')
src=src.rstrip()[:-1]+''' fprintf(stderr,"%.14g %.14g %.14g",lower,upper,ratio);
}'''
Path('audit.cpp').write_text(src)
subprocess.run('clang++ -O3 -march=native -ffast-math -std=c++17 audit.cpp -o audit',shell=True,check=True)
D=np.genfromtxt('../../round705/split/results.txt',names=True,encoding=None,dtype=None)
def test(job):
 name,width,h,dt=job
 c=float(name.lstrip('ABc'))
 raw=subprocess.run(['./audit',str(h),str(dt),str(width),'25',str(c)],input=prep(name,h),capture_output=True,check=True)
 lo,hi,rel=map(float,raw.stderr.split())
 d=np.frombuffer(raw.stdout).reshape(-1,3,12)
 t=np.arange(len(d))*.5; mask=t>=640
 X=d[:,1,7]
 slope=np.polyfit(t[mask],X[mask],1)[0]
 ref=D[(D['name']==name)&(D['width']==width)&(D['h']==h)&(D['dt']==dt)&(D['R']==120)][0]['shapeSlope']
 assert lo>.4 and rel>.4
 return [*job,lo,hi,rel,slope,abs(slope-ref)]
print('tag w h dt min max minRMSratio slope difference')
with ThreadPoolExecutor(4) as p:
 for row in p.map(test,[(n,w,h,dt) for n in ['Ac0.9','A1.1','B0.9','B1.1'] for w,h,dt in [(50,1,.0625),(-1,1,.0625),(50,.5,.03125)]]):
   print(*row,flush=True)
