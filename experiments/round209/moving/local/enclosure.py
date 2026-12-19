from inspect_local import *
from ball import basis
from tempfile import TemporaryDirectory
from functools import lru_cache
import time,subprocess
@lru_cache(maxsize=6)
def source(M):
    return basis(config(8,120,0.,0.,M))
def run():
    initial=json.loads(Path('linear.json').read_text())
    with TemporaryDirectory()as td:
        exe=td+'/sphere'
        subprocess.run(['c++','-O3','-std=c++17','-ffp-contract=fast','../sphere.cpp','-o',exe],check=True)
        gen=jobs(4)
        ids=(0,1,2,3,4,5,6,7,8)
        for idx in ids:
            name=list(gen)[idx];c=gen[name];M=c['M']
            f=Path(name+'.spheres')
            archive=json.loads(f.read_text()) if f.exists()else {}
            if len(archive)==100:continue
            base=Path('..')/name
            times,_=read(c,str(base),True);target=json.loads(Path(str(base)+'.ball').read_text())
            row=initial[name]['estimators']
            tail=' '.join(map(str,sequence(c)[18:]))+'\n'
            start=time.monotonic()
            for j in (294,393,303,384,343,*range(294,394)):
                if str(j) in archive:continue
                x={}
                for mode in ('complex','peak'):
                    s=row[mode+'_linear']['estimate']
                    assert 'fail'not in s
                    x[mode]=s['x']+s['v']*(j-294)/10
                for path in ('axis','charge','nominal'):x[path]=times[j]['paths'][path]['x']
                seq=standard(dict(c,steps=4*j))
                text=' '.join(map(str,seq))+' '+tail+' '.join(map(str,x.values()))+'\n'+source(M)
                v=subprocess.check_output([exe],input=text,text=True).splitlines()
                assert max(abs(y/times[j][k]-1)for y,k in zip(map(float,v[0].split()),'IQP'))<1e-7
                y={k:dict(zip(('center','intensity','charge','momentum','negative'),map(float,z.split())))for k,z in zip(x,v[1:])}
                if str(j/10)in target:
                    b=target[str(j/10)]
                    assert max(abs(y[p][q]-b[p][q])for p in ('axis','charge','nominal') for q in ('intensity','charge'))<1e-7
                archive[str(j)]=y
                f.with_suffix('.temp').write_text(json.dumps(archive,indent=1)+'\n')
                f.with_suffix('.temp').replace(f)
                if len(archive)in (1,2,5) or len(archive)%10==0:
                    print(name,j,len(archive),min(min(a['complex']['intensity'],a['complex']['charge']) for a in archive.values()),round(time.monotonic()-start,2),flush=True)
if __name__=='__main__':run()
