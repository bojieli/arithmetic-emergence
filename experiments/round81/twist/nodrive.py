from pathlib import Path
from run import expected,decode,allpairs
import tempfile,subprocess,json,cmath,math
def test():
    with tempfile.TemporaryDirectory() as d:
        exe=Path(d)/'nodrive'
        subprocess.run(['c++','-std=c++17','-O3','-ffp-contract=off','nodrive.cpp','-o',str(exe)],check=True)
        data=iter(subprocess.check_output([str(exe)]).decode().splitlines())
    rows=[]
    for q in (0,1,2,4):
        base={};max_w=err=missing=peakflat=0;minimum=math.inf;hits=passed=0
        sample=[]
        for a,b in allpairs:
            target=expected(q,a,b)
            for t in range(256):
                z=[];axis=[]
                for w in range(2):
                    x,y,c=map(float,next(data).split());z.append(complex(x,y));axis.append(c)
                max_w=max(max_w,abs(z[0]-z[1]))
                if b==0:base[a,t]=z[0]
                if min(a,b)<0:missing=max(missing,abs(z[0]))
                elif q:
                    phase=cmath.exp(1j*math.tau*target/5)
                    err=max(err,abs(z[0]-phase*base[a,t]),abs(base[a,t].imag))
                elif a:peakflat=max(peakflat,abs(z[0]))
                else:err=max(err,abs(z[0].imag))
                if t==21:
                    mag=abs(z[0]);prediction=decode(z[0]**2) if mag>1e-9 else None
                    passed+=prediction==target
                    if target is not None:
                        hits+=prediction==target;minimum=min(minimum,mag)
                    sample.append(dict(a=a,b=b,mag=mag,class_read=prediction,axis=axis))
        rows.append(dict(q=q,hits=hits,all_decisions=passed,min_active=minimum,max_parity=max_w,max_identity_error=err,
                         max_missing=missing,max_forbidden=peakflat,read=sample))
        print(q,hits,passed,minimum,max_w,err,missing,peakflat)
        assert max(max_w,err,missing,peakflat)<1e-10
    assert next(data,None) is None
    return rows
if __name__=='__main__':Path('nodrive.json').write_text(json.dumps(test(),indent=1)+'\n')
