from prepare import *
import tempfile,subprocess
def coupling(n,gamma):
    f0=m.f(1)[0];a=2/(2+.04*f0)
    B=m.transfer(0,n,1)[1]
    e=[1,(2-a)/a,(2-a)/a,1]
    K=m.K0/(n*n);alpha=3*(K+25*(1+m.K0-K))
    # derivative of four-slice transfer with respect to spatial symbol
    A,b,c,d=1.,0.,0.,1.
    u,v,w,z=0.,0.,0.,0.
    for f in m.f(1):
        r=2+.04*f
        u,v,w,z=r*u-w-.04*A,r*v-z-.04*b,u,v
        A,b,c,d=r*A-c,r*b-d,A,b
    speed=math.sqrt(-alpha*(u+z))
    return -.02*B*gamma*alpha*sum(v**3 for v in e)/speed
def make_rows():
    out=[];inputs=[]
    for n in [32,48]:
        for j in range(6):
            N=640*(2**j);P=1024*(4**j);q=2*m.pi/N;g=.32
            t=1j*coupling(n,g)*P*q
            ts=[3*t,(91/6)*t*t,(9/2)*t*t,(91/12)*t**3,(9/4)*t**3]
            out.append([n,N,P,q,ts])
            vals=[P,len(inputs),n,N,g,0]
            for k in [1,2]:
                y=m.eig(q*k,n,1)[1]
                vals+=[k,0,0,1,0,y.real,y.imag]
            vals+=[1,2,2,3,4,4,4,5]
            inputs.append(' '.join(map(str,vals)))
    return out,'\n'.join(inputs)+'\n'
def analyze(data,raw):
    rows=[]
    for line in raw.splitlines():
        a=line.split();n,N,P,q,ts=data[int(a[0])]
        if int(a[1])!=P:continue
        th=m.eig(4*q,n,1)[0]
        z=[complex(float(x),float(y))*cmath.exp(1j*P*th) for x,y in zip(a[2::2],a[3::2])]
        ratios=[z[1]/z[2],z[3]/z[4]]
        err=[abs(v/p-1) for v,p in zip(z,ts)]
        d=[abs(r/(91/27)-1) for r in ratios]
        print(n,N,P,*[format(v,'.6g') for v in [max(err),*d,abs(z[5]/z[3])]])
        rows.append(dict(n=n,N=N,P=P,q=q,coeff_err=err,ratios=[[r.real,r.imag] for r in ratios],ratio_err=d,direct=abs(z[5]/z[3])))
    Path('limit.json').write_text(json.dumps(rows,indent=2)+'\n')
if __name__=='__main__':
    data,inputs=make_rows()
    if '--recompute' in __import__('sys').argv:
        with tempfile.TemporaryDirectory() as d:
            exe=d+'/recurrence'
            subprocess.run(['c++','-std=c++17','-O3','predictor.cpp','-o',exe],check=True)
            text=subprocess.check_output([exe],input=inputs,text=True)
            Path('limit.txt').write_text(text)
    analyze(data,Path('limit.txt').read_text())
