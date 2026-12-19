import math as m, subprocess as sp, tempfile, pathlib, os, json
os.chdir(pathlib.Path(__file__).resolve().parent)
sp.run(['shasum','-a','256','-c','protocol.sha256'],check=True)
with tempfile.TemporaryDirectory() as d:
    exe=d+'/trace'
    sp.run(['c++','-std=c++17','-O3','trace.cpp','-o',exe],check=True)
    raw=sp.check_output([exe],text=True)
pathlib.Path('raw.txt').write_text(raw)
keys='mode L n steps H D tOut zOut tEcho zEcho pulseOut pulseEcho minTangential minRadial energyError'.split()
rows=[dict(zip(keys,map(float,line.split()),strict=True)) for line in raw.splitlines()]
iso=json.load(open('../../round131/mean/results.json'))['isolated']['0.01']
lapse=iso['N2']/iso['N0']-1
M=.01
F2=m.erf(2)-4*m.exp(-4)/m.sqrt(m.pi)
pot=M*(2/m.sqrt(m.pi)-m.erf(2)/2)
for r in rows:
    r['radar']=r['tEcho']/2
    H=r['H']
    if r['mode'] in (0,1):
        for x,path in [(2,'Out'),(4,'Echo')]:
            assert abs(r['z'+path]-(H*x+(H*x)**2/4))<1e-11
            assert abs(r['t'+path]-(x+H*x*x/2+H**2*x**3/12))<1e-11
    else:
        r['weakOut']=2*H+pot-M*F2/2
        r['weakEcho']=4*H-M*F2

        # Integral of (r-2)*M(<r)/r² dr, 0..2.
        r['weakRadar']=r['D']+4*H-M*F2/2-2*pot+M*sum((m.erf(x)-2*x*m.exp(-x*x)/m.sqrt(m.pi))/x for x in ((j+.5)/4096 for j in range(8192)))/4096
main=[r for r in rows if r['n']==1024 and r['steps']==64]
checks={}
for tag,n,t in [('space',512,64),('time',1024,32)]:
    q=[r for r in rows if r['n']==n and r['steps']==t]
    checks[tag]=max(abs(a[key]-b[key]) for a,b in zip(main,q,strict=True) for key in keys[5:10])
checks['pulse']=max(abs(a['z'+k]-a['pulse'+k]) for a in main for k in ['Out','Echo'])
checks['shellFirstIntegral']=max(a['energyError'] for a in main)
checks['isolatedDistance']=abs(iso['D']-main[-1]['D'])
assert max(checks.values())<1e-8 and min(a['minRadial'] for a in main)>.9
print(checks,lapse)
for r in main:
    if r['mode']>1:print([r[k] for k in ['L','zOut','weakOut','zEcho','weakEcho','radar','weakRadar']])
pathlib.Path('results.json').write_text(json.dumps(dict(columns=keys,reference=iso,lapseEstimate=lapse,checks=checks,main=main,all=rows),indent=2)+'\n')
