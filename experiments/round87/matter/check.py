from pathlib import Path
import json,sys,tempfile,subprocess
if '--gpu' in sys.argv:
    from jobs import job,pi
    # Reuse the exact production remote compilation and input protocol.
    script=Path('launch.py').read_text().split('script="""')[1].split('cases=json.loads')[0]
    remote=script.split('"""+Path')[0]+Path('matter.cu').read_text()+script.split('.read_text()+"""')[1].split('"""')[0]
    lines=[]
    for i,(top,amp) in enumerate([(True,25),(False,80)]):
        c=job(top,2*pi/40,1.15,amp,40,80,24)
        lines.append(' '.join(map(str,[i,c['m'],c['n'],c['steps'],c['r'],c['width'],c['q'],c['amp'],c['speed'],c['frequency'],*c['previous'],*c['cell']])))
    data='\n'.join(lines)+'\n'
    Path('check.in').write_text(data)
    gpu=subprocess.check_output(['ssh','-T','cloudml',remote],text=True,input=data)
    Path('check.txt').write_text(gpu)
with tempfile.TemporaryDirectory() as d:
    exe=Path(d)/'reference'
    subprocess.run(['c++','-std=c++17','-O3','check.cc','-o',exe],check=True)
    cpu=subprocess.check_output([exe],text=True,input=Path('check.in').read_text())
rows=[]
for a,b in zip(cpu.splitlines(),Path('check.txt').read_text().splitlines()):
    x=list(map(float,a.split()));z=list(map(float,b.split()))
    y=z[:2]+[z[3]]+z[16:]
    assert x[:2]==y[:2]
    err=max(abs(i-j)/max(1,abs(i)) for i,j in zip(x,y))
    assert err<1e-9
    rows.append(dict(i=int(x[0]),tick=int(x[1]),error=err))
assert len(rows)==8
print('largest CPU reference discrepancy',max(z['error'] for z in rows))
Path('check.json').write_text(json.dumps(rows,indent=1)+'\n')
