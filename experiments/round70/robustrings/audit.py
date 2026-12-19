"""Compare C++ host directions with an independent enumeration of closed paths."""
from pathlib import Path
from planner import rectangles,T
from itertools import product
import subprocess,tempfile,hashlib,json
def planner_bytes():
    s=Path('wave.cu').read_text()
    s=s[s.index('    vector<unsigned char> blocks'):s.index('    unsigned char *ptr;')]
    cpp='#include <iostream>\n#include <vector>\n#include <cstdlib>\nusing namespace std;int main(){int table[2500];for(auto&x: table)cin>>x;\n'+s+'cout.write((char*)blocks.data(),blocks.size());}'
    with tempfile.TemporaryDirectory() as d:
        path=Path(d)/'planner'
        subprocess.run(['c++','-O2','-std=c++17','-x','c++','-','-o',str(path)],input=cpp,text=True,check=True)
        return subprocess.run([str(path)],input=' '.join(map(str,T)).encode(),stdout=subprocess.PIPE,check=True).stdout
def run():
    data=planner_bytes();assert len(data)==56250000
    total=paired=count=0
    for R,n,t,Y,Z in product((24,36),range(-2,3),range(10),range(5),range(5)):
        block=bytearray(22500)
        for s,d,b,A,h in rectangles(n,t,R,Y,Z):
            loop=([(i,s*d) for i in range(-A,A)]+[(A,s*k) for k in range(d,b)]+
                  [(i,s*b) for i in range(A,-A,-1)]+[(-A,s*k) for k in range(b,d,-1)])
            if h==1:loop.reverse()
            assert len(loop)==4*A+2*(b-d)
            total+=1;paired+=b<=R
            for (u,v),(x,y) in zip(loop,loop[1:]+loop[:1]):
                off=(u+74)*150+v+74
                assert not block[off]
                block[off]={(-1,0):1,(1,0):2,(0,-1):3,(0,1):4}[x-u,y-v]
        assert data[count*22500:(count+1)*22500]==block
        count+=1
    return dict(rows=count,rectangles=total,paired=paired,byte_count=len(data),sha256=hashlib.sha256(data).hexdigest())
if __name__=='__main__':
    out=run();Path('audit.json').write_text(json.dumps(out,indent=1)+'\n');print(out)
