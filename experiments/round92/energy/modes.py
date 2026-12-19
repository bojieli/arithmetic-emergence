from run import *
import subprocess,tempfile
def compute():
    rows=[x for x in json.loads(Path('observations.json').read_text()) if x['c']['amp']==.2]
    data=[]
    for i,x in enumerate(rows):
        c=x['c']
        if Path(f'spectrum{i}.txt').exists():continue
        for cut in (6,7):
            data.append(' '.join(map(str,[i,c['m'],c['n'],c['steps'],int(c['top']),cut,c['width'],c['amp'],c['q'],c['speed'],*c['previous'],*c['cell']])))
    if data:
        with tempfile.TemporaryDirectory() as d:
            exe=Path(d)/'modes'
            subprocess.run(['c++','-std=c++17','-ffp-contract=off','-O3','modes.cc','-o',exe],check=True)
            text=subprocess.check_output([exe],input='\n'.join(data)+'\n',text=True)
        lines={}
        for s in text.splitlines():lines.setdefault(int(s.split()[0]),[]).append(s)
        for i,r in lines.items():Path(f'spectrum{i}.txt').write_text('\n'.join(r)+'\n')
    out=[]
    for i,x in enumerate(rows):
        d={6:[],7:[]};base=initial(x['c'])
        for s in Path(f'spectrum{i}.txt').read_text().splitlines():
            k,cut,t,v,a,b=s.split()
            assert int(k)==i and int(t)==8*len(d[int(cut)])
            d[int(cut)].append((float(v),float(a),float(b)))
        assert len(d[6])==len(d[7])==len(x['observed'])
        y=dict(n=x['n'],i=x['i'])
        for cut in [6,7]:
            z=d[cut];scale=z[0][2]
            y[f'power{cut}']=1-z[0][0]/base
            y[f'rms{cut}']=rms((u[2]-w[1])/scale for u,w in zip(z,x['observed']))
            y[f'quad{cut}']=rms((u[1]-w[0])/scale for u,w in zip(z,x['observed']))
        y['change']=rms((u[2]-v[2])/scale for u,v in zip(d[6],d[7]))
        print(y)
        out.append(y)
    Path('modes.json').write_text(json.dumps(out,indent=1)+'\n')
if __name__=='__main__':compute()
