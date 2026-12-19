from radial import *
from analysis import read,pathinfo
from free import bands
from ball import basis
import tempfile,subprocess
def config0(d,L,g=0):
    return config(d,L,0.,g,L//5,45,True,.1)
def run():
    subprocess.run([sys.executable,'build.py'],check=True)
    stats={}
    with tempfile.TemporaryDirectory() as tmp:
        for exe in ('sphere','free'):
            subprocess.run(['c++','-O3','-std=c++17',exe+'.cpp','-o',tmp+'/'+exe],check=True)
        for d,L in ((2,90),(2,120),(8,90),(8,120)):
            name=f'd{d}L{L}';c=config0(d,L)
            z=' '.join(f'{x.real} {x.imag}'for x in lattice(L))+'\n'
            def header(c):return ' '.join(map(str,sequence(c)))+'\n'+z
            def evaluate(task,text):return subprocess.check_output([tmp+'/'+task],input=text,text=True)
            if not Path(name+'.spec').exists():
                Path(name+'.spec').write_text(evaluate('free',header(c)+bands(c)))
            records=read(c,name,True)[0];B=basis(c);out={}
            for t in (29.4,30.3,34.3,38.4,39.3,40.,45.):
                rows=evaluate('sphere',header(dict(c,steps=round(t/c['h'])))+'0 0 0 0 0\n'+B).splitlines()
                total=list(map(float,rows[0].split()));obs=records[round(t*10)]
                assert max(abs(val/obs[key]-1)for val,key in zip(total,'IQP'))<1e-8
                _,I,Q,P,negative=map(float,rows[1].split())
                out[str(t)]=dict(intensity=I,charge=Q,momentum=P,negative=negative)
                print(name,t,I,Q,flush=True)
            q=records[294:394]
            stats[name]=dict(config=c,times=out,min_phase=min(pathinfo(c,records,'axis',393)[2]['min_phase_step'],99),
                 min_focus_ratio=min(abs(x['paths']['axis']['signal'])for x in q)/max(abs(x['paths']['axis']['signal'])for x in q),
                 drift=max(abs(r['Q']/records[0]['Q']-1)for r in records))
            Path('test.json').write_text(json.dumps(stats,indent=1)+'\n')
if __name__=='__main__':run()
