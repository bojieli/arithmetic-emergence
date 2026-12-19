from launch import *
from radial import M
raw=Path('direct.cpp').read_text()
src='''
  double F100=0;
  for(int ii: {cut/2,cut}){
    for(int j=0;j<B;j++){
        double a=v[ii*B+j], b=derivative(ii*B+j,ii);
        if(ii==cut/2)F100-=C*a*b;
        printf(" %.12g %.12g",a,b);
    }
  }
  printf(" %.14g %.14g %.14g %.14g %.14g %.14g\\n",t*dt,F100,F,intF,work,X100);
'''
raw=raw.replace('double intF=0','double X100=0,old100=0; double intF=0')
raw=raw.replace('if(t%lround(.4/dt)==0){','''double f100=0;
    for(int j=0;j<B;j++)f100-=C*v[cut/2*B+j]*derivative(cut/2*B+j,cut/2);
    if(t)X100+=.5*dt*(old100+f100);
    old100=f100;
    if(t%lround(.4/dt)==0){''')
raw=raw[:raw.index('     double e=0;')]+src+raw[raw.index('    }\n    for(int i=1;i<last;i++){\n     double D=damp'):]
Path('probe.cpp').write_text(raw)
subprocess.run('g++ -O3 -march=native -ffast-math probe.cpp -o probe',shell=True,check=True)
def run(job):
    w,h,dt=job
    name=f'q{w}_{h}_{dt}'
    init(np.load(f'../r466/dipfine_{w}_4.npz'),h,200,name+'.bin')
    with open(name+'.txt','w') as f:subprocess.run(['./probe',str(h),str(dt),'0',name+'.bin','400','12000'],stdout=f,check=True)
    print(name,flush=True)
jobs=[(.388,h,dt) for h,dt in [(1,.05),(1,.025),(.5,.025),(.5,.0125)]]
jobs+=[(w,1,.025) for w in [.3878,.3882,.387,.3894]]
with ThreadPoolExecutor(4) as p:list(p.map(run,jobs))
