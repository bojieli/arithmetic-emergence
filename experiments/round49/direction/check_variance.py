"""Secondary numerical check after seeing round-off in tiny core fractions."""
from launch import *
import math
if '--gpu' in sys.argv:
    cases=[x for x in jobs('validation') if x[4]==0 and x[6]==.4]
    args=' '.join(' '.join(map(str,q)) for q in cases)
    src=Path('direction.cu').read_text()
    src=src.replace('double A=0,P=0,D=0;', 'double A=0,P=0,D=0,a[5],b[5];')
    src=src.replace('A+=q;P+=v;D+=q*q+v*v;', 'A+=q;P+=v;a[i%5]=q;b[i%5]=v;')
    src=src.replace('z=D-(A*A+P*P)/5;', 'for(int j=0;j<5;j++){double p1=a[j]-A/5,p2=b[j]-P/5;z+=p1*p1+p2*p2;}')
    with open('variance.txt.part','wb') as f:
        subprocess.run(['ssh','-T','-o','BatchMode=yes','-o','ConnectTimeout=8','cloudml',remote+args],input=src.encode(),stdout=f,check=True)
    Path('variance.txt.part').replace('variance.txt')
def read(file):
    data={}
    for line in Path(file).read_text().splitlines():
        m,h,n,g,d,v,e,t,*a=map(float,line.split())
        if g==0 and v==.4:data.setdefault((d,e),[]).append(a)
    return data
a=read('validation.txt');b=read('variance.txt')
assert a.keys()==b.keys() and len(a)==6
out=[]
for k,r in a.items():
    s=b[k]
    assert len(r)==len(s)==361
    assert all(y[5]>=0 for y in s)
    error=max(abs(x[5]-y[5]) for x,y in zip(r,s))
    assert error<1e-7
    result=dict(axis=k[0],epsilon=k[1],max_core_change=error,orig_min=min(x[5] for x in r),direct_min=min(x[5] for x in s),direct_end=s[-1][5])
    print(result);out.append(result)
Path('variance.json').write_text(json.dumps(out,indent=2)+'\n')
