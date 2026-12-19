from pathlib import Path
import numpy as np,subprocess
import concurrent.futures as cf
src=Path('../../round466/native')
def build():
 s=(src/'weak.cpp').read_text()
 s=s[:s.index(' double A[5][5];')]+'''
 double C=0,work=0; FILE *hist=argc==8?fopen(argv[7],"wb"):nullptr;
 for(int t=0;t<=lround(end/dt);t++){
   if(hist && t*dt<=200 && t%lround(.5/dt)==0){
     fwrite(u.data(),8,(lround(230/h)+2)*B,hist);
     fwrite(v.data(),8,(lround(230/h)+2)*B,hist);
   }
   if(t%lround(.5/dt)==0){
     printf("%g",t*dt);
     for(double R:{0.,12.,35.}){
       double real=0,im=0;
       for(int i=1;i<=(R==0?1:lround(R/h));i++)
        for(int x=0;x<(R==0?1:5);x++){
         double weight=0;
         for(int z=0;z<5;z++)weight+=q[i*25+x*5+z]*cos(4*M_PI*z/5)*i*h;
         for(int z=0;z<5;z++){
            double val=u[i*25+x*5+z]*weight;
            real+=val*cos(4*M_PI*z/5);im+=val*sin(4*M_PI*z/5);
         }
        }
       printf(" %.13g %.13g",real,im);
     }
     printf("\\n");
   }
 '''+s[s.index('    for(int i=1;i<last;i++){\n     double D='):]
 s=s.replace('mass=argc>7?atof(argv[7]):-1','mass=-1')
 Path('rad.cpp').write_text(s)
 subprocess.run('g++ -std=c++17 -O3 -ffast-math rad.cpp -o rad',shell=True,check=True)
def task(job):
 w,N,mode,h,dt,save=job
 d=np.load(src/f'native_{w}_{N}.npz')
 tag=f'{w}_{N}_{mode}_{h}_{dt}'
 n=int(1000/h)+2
 grid=np.arange(n)*h
 from scipy.interpolate import CubicSpline
 def interp(field):return CubicSpline(d['r'],d[field],axis=0)(grid)
 np.r_[w,0,(interp('X')-1).ravel(),interp('P').ravel()].tofile(tag+'.bin')
 args=['./rad',str(h),str(dt),str(mode),tag+'.bin','400','1600']
 if save:args.append('hist%d.bin'%N)
 with open(tag+'.txt','w') as out:subprocess.run(args,stdout=out,check=True)
 print(tag,flush=True)
def jobs():
 for w in (.394591845,.407):
  for h,dt in [(1,.1),(1,.05),(.5,.05)]:
   for N,m in [(4,0),(1,0),(1,1)]:
    yield(w,N,m,h,dt,w<.4 and h==.5 and m==0)
if __name__=='__main__':
 build()
 with cf.ThreadPoolExecutor(2) as pool:list(pool.map(task,jobs()))
