from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import tempfile,subprocess
s=Path('../../round1212/independent/ode.cpp').read_text()
def change(a,b):
    global s
    assert s.count(a)==1,a
    s=s.replace(a,b)
change('int n,type;','int n,type; double eta;')
change('h=atof(argv[1]);','eta=atof(argv[6]);h=atof(argv[1]);')
change('double q=mod(i,a)/16.;','double q=mod(i,a)/16.,split=eta*shape[i]*a/16.;')
change('double yprime=','double shifted=(1+f.u)*(du2(f.u,x[(j+2)%5].u)+du2(f.u,x[(j+3)%5].u));double yprime=')
change('-q*local,','-q*local+split*(shifted-local),')
change('u+=f*f;','double m=du2(s[i][j].u,s[i][(j+2)%5].u);u+=(1-eta)*f*f+eta*m*m;')
change('onsite+=.5*f.p*f.p+mod(i,a)*delta*delta/64;','double alt=du2(f.u,s[i][(j+2)%5].u);onsite+=.5*f.p*f.p+(mod(i,a)*delta*delta-eta*shape[i]*a*(alt*alt-delta*delta))/64;')
p=Path('../../round1216/field/local.inc').read_text()
p=p[:p.index('void potential')]+p[p.index('void local'):]
p=p.replace('for(int mode=0;mode<5;mode++)','for(int mode=0;mode<3;mode++)')
p=p.replace('if(mode<=1)potential(path,time,mode==0?1.:.9);','').replace('if(mode==2||mode==3){','{')
p=p.replace('raw+=.5*c2*wave/freq;','if(!mode||j==mode-1)raw+=(mode?1.:.5)*c2*wave/freq;')
p=p.replace('(mode==2?10.25:0)','10.25').replace('time==368','time==216')
p=p.replace('path.speed.push_back(raw);','printf(" %.16g",raw);path.speed.push_back(raw);')
change('double measure(',p+'\ndouble measure(')
a=s.index(' double mid=M/E');b=s.index(' puts("");',a)
s=s[:a]+''' printf("%.12g %.16g %.16g",t,E*h/5,work);
 local(s,t);
 for(int j=0;j<3;j++){
   double r=0;for(int i=0;i<n;i++)if(abs(pos(i)-paths[j].xs.back())<24)r+=e[i];
   printf(" %.16g",r/E);
 }
'''+s[b:]
with tempfile.TemporaryDirectory(dir='.') as tmp:
    c=Path(tmp)/'split.cpp';c.write_text(s)
    exe=Path(tmp)/'solve'
    subprocess.run(['c++','-O3','-march=native','-std=c++17',c,'-o',exe],check=True)
    def go(q):
        h,a,eta=q
        out=subprocess.run([exe,str(h),str(int(32*h)),str(int(eta>=0)),str(a),'1',str(max(eta,0))],capture_output=True,check=True)
        assert len(out.stdout.splitlines())==865
        with open(f'{h}_{a}_{eta}.dat','wb') as f:f.write(out.stdout)
        print(h,a,eta,out.stderr.decode(),flush=True)
    with ThreadPoolExecutor(3) as pool:list(pool.map(go,[(h,a,k) for h in (.25,.125) for a in (1,.0625) for k in (-1,0,.1,.25,.7)]))
