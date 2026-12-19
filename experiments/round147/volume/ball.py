from design import *
from analysis import paths,read
from eig import harper
from tempfile import TemporaryDirectory
import time,subprocess,sys
def basis(c):
    m=c['M'];h=c['h'];L=c['period']
    chi=[1]+[(sqrt(5)-1)/4]*4;norm=sum(v*v for v in chi)
    out=[]
    for i in range(-m,m+1):
        kx=tau*i/L*h
        for j in range(-m,m+1):
            ky=tau*j/L*h;roots,cell=harper(-2,ky,kx)
            for z,v in zip(roots,cell):
                a=sum(x.conjugate()*y for x,y in zip(v,chi))
                vec=[q for y in v for q in ((a*y).real,(a*y).imag)]
                out.append(' '.join(map(str,[z,abs(a)**2/norm,*vec])))
    return '\n'.join(out)+'\n'
def calculate(exe,k,c,B0):
    obs=read(c,k,True)[0][round(30/c['cadence'])]
    center={key:row['x'] for key,row in obs['paths'].items() if key!='axis'}
    text=' '.join(map(str,sequence(c)))+'\n'+' '.join(map(str,center.values()))+'\n'+B0
    rows=subprocess.check_output([exe],input=text,text=True).splitlines()
    total=list(map(float,rows[0].split()))
    assert max(abs(v/obs[key]-1) for v,key in zip(total,'IQP'))<1.e-8
    result={}
    for key,row in zip(center,rows[1:]):
        result[key]=dict(zip(('mesh_center','intensity','charge','momentum','negative'),map(float,row.split())))
    return result
if __name__=='__main__':
    with TemporaryDirectory() as tmp:
        exe=tmp+'/ball'
        subprocess.run(['c++','-std=c++17','-O3','-ffp-contract=fast','ball.cpp','-o',exe],check=True)
        sets=list(map(int,sys.argv[1:])) or [0,1,3,4,5,9,11]
        for j in sets:
            z=jobs(j);start=time.monotonic();B0=basis(next(iter(z.values())))
            for k,c in z.items():
                if c['gamma']:continue
                out=calculate(exe,k,c,B0)
                Path(k+'.ball').write_text(json.dumps(out,indent=1)+'\n')
                print(k,round(time.monotonic()-start,2),*[round(min(q['intensity'],q['charge']),5) for q in out.values()],flush=True)
