from pathlib import Path
import concurrent.futures,subprocess,tempfile
src=Path('../../round1212/independent/ode.cpp').read_text().replace('384','640').replace('768/h','1280/h').replace('216','368')
assert '640' in src
src=src.replace('double measure(',Path('local.inc').read_text()+'\ndouble measure(')
a=src.index(' double mid=M/E')
b=src.index(' puts("");',a)
src=src[:a]+''' printf("%.12g %.16g %.16g",t,E*h/5,work);
 local(s,t);
 for(auto& path:paths) {
   double r=0;for(int i=0;i<n;i++)if(abs(pos(i)-path.xs.back())<24)r+=e[i];
   printf(" %.16g",r/E);
 }
'''+src[b:]
with tempfile.TemporaryDirectory(dir='.') as tmp:
    c=Path(tmp)/'field.cpp';c.write_text(src)
    exe=Path(tmp)/'solve'
    subprocess.run(['c++','-O3','-march=native','-std=c++17',c,'-o',exe],check=True)
    def go(q):
        h,k=q
        out=subprocess.run([exe,str(h),str(int(32*h)),str(k),'1','1'],capture_output=True,check=True)
        assert len(out.stdout.splitlines())==1473
        with open(f'{h}_{k}.dat','wb') as f:f.write(out.stdout)
        print(h,k,out.stderr.decode(),flush=True)
    with concurrent.futures.ThreadPoolExecutor(3) as pool:list(pool.map(go,[(h,k) for h in (.25,.125) for k in range(3)]))
