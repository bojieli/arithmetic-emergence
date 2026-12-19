import numpy as np, subprocess
from pathlib import Path
s=Path('radial.cpp').read_text().replace('intflux100 work','intflux100 work N1 N2 odd').replace('t%lround(2/dt)','t%lround(10/dt)')
i=s.index('     printf(" %.12g %.12g %.12g %.12g')
s=s[:i]+r'''
    double n1=0,n2=0,odd=0;
    for(int i=1;i<=cut;i++)for(int x=0;x<5;x++)for(int z=0;z<5;z++){
      int k=i*25+x*5+z;
      odd+=pow((u[k]-u[i*25+(5-x)%5*5+z])*.5,2);
      for(int a=0;a<5;a++){
        double y=u[i*25+x*5+a]*v[k];
        n1+=y*.2*sin(2*M_PI*(z-a)/5);
        n2+=y*.4*sin(4*M_PI*(z-a)/5);
      }
    }
    printf(" %.12g %.12g %.12g %.12g %.12g %.12g %.12g\n",e,F,intF,work,n1*C*h,n2*C*h,sqrt(odd*C*h));fflush(stdout);
'''+s[s.index('    }\n    for(int i=1;i<last;i++){\n     double D=damp',i):]
Path('odd.cpp').write_text(s)
subprocess.run('g++ -march=native -O3 odd.cpp -o odd',shell=True,check=True)
s=Path('init.py').read_text().replace("['1.0','1.2']","['1.0','1.2','w0.391000','w0.388200']").replace('[.5,.25]','[1]').replace('[0]','[0,1e-5]').replace('eps*np.cos(z/2)','0)+eps*np.sin(2*np.pi*np.arange(5)[None,:,None]/5)*np.exp(-(r[:,None,None]/15)**2)*(np.cos(z/2)+np.cos(z)')
exec(s)
import concurrent.futures
def one(path):
 with open(str(path).replace('init','odd').replace('.bin','.txt'),'w') as f:subprocess.run(['./odd','1','.2','0',str(path),'400','20000'],stdout=f,check=True)
with concurrent.futures.ThreadPoolExecutor(4) as pool:list(pool.map(one,Path('.').glob('init*_1_*.bin')))
