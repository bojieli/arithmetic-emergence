from pathlib import Path
p=Path('../../round519/quiet')
src=(p/'quiet.cu').read_text()
s=src[:src.index('    for(int a=11;')]+'''    for(int a=11;a<argc;a+=2){
      double t=i*dt-atof(argv[a]),c=atof(argv[a+1]),b=2*M_PI/D;
      if(t>0&&t<D)F+=c*2*pow(sin(M_PI*t/D),2.)/D;
      if(t>0)G+=c*(t>=D?t-D/2:(.5*t*t+(cos(b*t)-1)/(b*b))/D);
    }
'''+src[src.index('    double imp=lam'):]
Path('smooth.cu').write_text(s)
s=(p/'run.py').read_text().split('from design import')[0].replace("'./quiet'","'./smooth'")
Path('motion.py').write_text(s+'''
from basis import *
gpu=int(sys.argv[1])
assert gpu in (2,3)
b=np.loadtxt('selected.txt')
assert abs(sum(B@b))<1e-10 and abs(starts@(B@b))<1e-9
for speed in [.016,.008]:
 for i in ([0,2] if gpu==2 else [1,3]):
    start=time.time()
    run(np.column_stack([starts,B@b]).ravel(),0,freq[i],180,speed,1,.05,905,1350,style='winner')
    print(i,speed,time.time()-start,flush=True)
''')
