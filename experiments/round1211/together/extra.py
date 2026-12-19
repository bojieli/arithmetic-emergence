from jobs import *
s=Path('together.cpp').read_text().replace('768/h','1280/h').replace('T+88','T+240').replace('auto eval=','double x0=0,v0=0; auto eval=')
s=s.replace('double pos=xe;', '''if(t==T){x0=xe;v0=B*P/E;}
    double pos=atoi(argv[11])==1?xq:(atoi(argv[11])==2 && t>T? x0+v0*(t-T):xe);''')
s=s.replace('q=qr*qr+qi*qi;', 'q=0;for(int j=0;j<5;j++)q+=u[i+j*n]*u[i+j*n];')
assert 'T+240' in s and 'x0=xe' in s and 'j++)q+=' in s
s=s.replace('for(int mode:{1,2}){','for(int sensor=0;sensor<3;sensor++)for(int mode:{1,2}){').replace('atoi(argv[11])','sensor')
Path('extra.cpp').write_text(s)
subprocess.run(['clang++','-O3','-ffast-math','-mcpu=native','-std=c++17','extra.cpp','-o','extra'],check=True)
def ext(task):
 h,kind=task
 f=Path(f'data/extra_{h}_{kind}.dat')
 if f.exists():return
 q=subprocess.check_output(['./extra',*map(str,[1,12,max(1,kind),h,4,int(kind>0),128,96,1,1])])
 assert len(q.splitlines())==1473
 f.write_bytes(q);print(task,flush=True)
with ThreadPoolExecutor(3) as pool:list(pool.map(ext,[(h,k) for h in (.125,.0625) for k in range(3)]))
