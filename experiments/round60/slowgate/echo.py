"""Resource-control study, separate from the fixed movement schedule."""
from pathlib import Path
import hashlib,sys,json,math
from gpu import launch,cell,root
from run import center_error,decode
def configs():
    for mode in (11,12):
        for b in range(-2,3):yield 0,1,b,mode,*cell()
    for mode in (21,22):yield 0,-2,-2,mode,*cell()
def source():
    s=(root/'wave.cu').read_text()
    s=s.replace('snapshot[8]','snapshot[10]').replace('m.v=.35;','m.v=rate%10==1?.35:7./12;')
    s=s.replace('for(int tick=0;tick<=300;tick++)','int finalTick=rate%10==1?420:300;\n    for(int tick=0;tick<=finalTick;tick++)')
    s=s.replace('if(tick%50==0||tick==215)','if(tick%50==0||tick==finalTick)')
    s=s.replace('m,tick*m.dt,rows','m,.35*min(tick,300)*m.dt/m.v,rows')
    s=s.replace('if(tick==300)break;', 'if(tick==finalTick)break;')
    s=s.replace('int frames=1;','int frames=(active&&offset<10)?2:1;')
    s=s.replace('if(!pilot&&active)','if(!pilot&&active&&s==0)')
    s=s.replace('__global__ void gate','''__global__ void reverse_velocity(double*v,int N,double rho){
 int i=blockIdx.x*blockDim.x+threadIdx.x;if(i<N)v[i]*=-rho;
}
__global__ void gate''')
    s=s.replace('kick<<<blocks,256>>>(u,v,nullptr,m,dz,m.dt/frames);','''kick<<<blocks,256>>>(u,v,nullptr,m,dz,m.dt/frames);
          if(frames==2)reverse_velocity<<<blocks,256>>>(v,N,rate>=20?.9999:1.);''')
    assert 'snapshot[10]' in s and s.count('reverse_velocity')==2
    return s
def analyze():
    D={}
    for l in Path('echo.txt').read_text().splitlines():
        r=list(map(float,l.split()))
        assert len(r)==34 and all(map(math.isfinite,r))
        D.setdefault(tuple(map(int,r[:4])),[]).append(r)
    assert set(D)=={cfg[:4] for cfg in configs()}
    out=[]
    for (axis,a,b,mode),R in D.items():
        assert [r[4] for r in R]==list(range(0,61,10))+([70,80,84] if mode%10==1 else [])
        for n in ([7,10] if mode%10==1 else [7]):
            r=R[n-1];channel=[r[k]/math.sqrt(r[7]*r[8]) for k in (9,10,11,12)]
            pred=decode(channel,-1);label=a*b%5
            dot=r[[9,11,31,32,12][-label%5]]
            error=math.sqrt(max(0.,(r[7]+r[8]-2*dot)/r[7]))
            pilot=center_error(R[:n],axis,17)
            signal=center_error(R[:n],axis,23)
            fraction=min(r[7]/r[5],r[8]/r[6])
            retention=min(r[7]/R[0][5],r[8]/R[0][6])
            ok=pred['temporal']==label and error<.1 and max(pilot,signal)<=2.1 and fraction>.5 and retention>.25
            out.append(dict(mode=mode,a=a,b=b,time=r[4],label=label,prediction=pred,shape_error=error,pilot_error=pilot,
               signal_error=signal,min_fraction=fraction,min_retention=retention,channels=channel,success=ok))
            print(mode,a,b,int(r[4]),pred['temporal'],pred['pilot'], '%.3g %.4g %.4g %.4g'%(error,signal,fraction,retention),ok)
    Path('echo.json').write_text(json.dumps(out,indent=1,allow_nan=False)+'\n')
if __name__=='__main__':
    assert hashlib.sha256(Path('echo.md').read_bytes()).hexdigest()==Path('echo.sha256').read_text().split()[0]
    if '--launch' in sys.argv:launch('echo.txt',configs(),source())
    analyze()
