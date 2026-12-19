import runpy
model=runpy.run_path('run.py')
globals().update({k:v for k,v in model.items()if not k.startswith('_')})
from contextlib import contextmanager
from design import K0
@contextmanager
def detector(speed2):
    state=[]
    for f,n,v in [(estimate,'speed',speed2**.5),(estimate,'c2',speed2),(diagnose,'c2',speed2)]:
        state.append((f.__globals__,n,f.__globals__[n]));f.__globals__[n]=v
    try:yield
    finally:
        for g,n,v in state:g[n]=v
def test(td,d,L,cases):
    baseline=json.loads((path/f'latticed{d}L{L}.json').read_text())
    ideal=json.loads((path/f'continuumd{d}L{L}.json').read_text())
    correction=1.-24.*K0/(25*(1+K0)*d**2)
    refs={};records={}
    for n,c0 in cases.items():
        while os.getloadavg()[0]>25:time.sleep(15)
        c=setup(d,L,c0['mode'],c0['velocity'],0.)
        speed2=c['c2']*correction;h=c['h']
        row=records[n]={}
        for label in 'BDE':
            if label=='B':u=lattice(td/'corrected',c)
            elif label=='D':u=continuum(td,dict(c,c2=speed2))
            else:u=lattice(td,c)
            with detector(speed2 if label=='E'else c['c2']):
                if not c['velocity']:
                    e=estimate('complex',h,*u[294][:2])
                    refs[label]=library_at(u,h,e['x'])
                    continue
                row[label]=diagnose([u[t]for t in range(294,394)],refs[label],h)
        if not c['velocity']:continue
        row['A']=baseline[n]['clock'];row['C']=ideal[n]['clock']
        print(n,[tuple((round(row[k].get('ratio',0),7),row[k].get('accepted')))for k in 'ABCDE'],flush=True)
    return dict(neutral_c2_ratio=correction,records=records)
def main():
    with tempfile.TemporaryDirectory()as folder:
        td=Path(folder)
        (td/'corrected').mkdir()
        original=(blind.parent/'local/local.cpp').read_text()
        assert original.count('H=1+K0-K,')==1
        (td/'corrected/local.cpp').write_text(original.replace('H=1+K0-K,','H=1+K0-K/25.,'))
        for target,src in [(td/'corrected/local',td/'corrected/local.cpp'),(td/'local',blind.parent/'local/local.cpp'),(td/'continuum',path/'continuum.cpp')]:
            subprocess.run(['c++','-O3','-std=c++17',src,'-o',target],check=True)
        for (d,L),cases in groupings().items():
            if L==50:continue
            ans=test(td,d,L,cases)
            (path/f'speedd{d}L{L}.json').write_text(json.dumps(ans,indent=1,allow_nan=False)+'\n')
if __name__=='__main__':main()
