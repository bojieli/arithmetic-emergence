"""Compile the actual C++ path function in isolation and test its range and endpoint."""
from pathlib import Path
import math,tempfile,subprocess,json
from gpu import primary,domain,path
from run import decode
def audit():
    src=Path('wave.cu').read_text()
    func=src[src.index('int word('):src.index('struct Row')]
    broken=func.replace('int word(', 'int original(').replace('d*(x%P)','d*x')
    code='#include <iostream>\n#include <cmath>\nusing namespace std;\n'+func+broken+r'''
int main(){
 int p,m;
 while(cin>>p>>m){
    for(int a=-p/2;a<p-p/2;a++)
    for(int b=-p/2;b<p-p/2;b++)
    for(int x=0;x<m;x++)cout<<word(x,a,b,m,p)<<" "<<original(x,a,b,m,p)<<"\n";
 }
}
'''
    with tempfile.TemporaryDirectory() as d:
        f=Path(d)/'audit.cpp';f.write_text(code)
        exe=f.with_suffix('')
        subprocess.run(['c++','-std=c++17','-O2',str(f),'-o',str(exe)],check=True)
        trials=''.join(f'{p} {m}\n' for p,r,m in primary)
        lines=iter(subprocess.check_output([exe],input=trials,text=True).splitlines())
    out=[]
    for p,r,m in primary:
        bad=0
        for a in domain(p):
            for b in domain(p):
                for x in range(m):
                    actual,old=map(int,next(lines).split())
                    assert actual==path(a,b,p)==a*b%p
                    bad+=old!=actual
        q=p//math.gcd(p,r)
        B=math.tau*r/p
        def template(j):
            c0=math.cos(B*j);c1=math.cos(B*(j-1))
            return complex(c0,(c1-c0*math.cos(B))/math.sin(B))
        for k in range(p):
            for z in range(p):
                assert decode(template(k+z),template(z),q,pow(r//math.gcd(p,r),-1,q))==k%q
        out.append(dict(p=p,r=r,m=m,tests=m*p*p,original_mismatches=bad,corrected_mismatches=0,ideal_phase_tests=p*p))
    Path('audit.json').write_text(json.dumps(out,indent=1)+'\n')
if __name__=='__main__':audit()
