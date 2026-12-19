import json,tarfile
from statistics import mean
from pathlib import Path
def svg(s):out.append(s)
def label(x,y,t,size=16,color='#243750',weight=400):
    svg(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{color}">{t}</text>')
def path(points,color,width=2):
    svg('<polyline points="'+' '.join(f'{x:.2f},{y:.2f}' for x,y in points)+f'" stroke="{color}" stroke-width="{width}" fill="none"/>')
out=['<svg xmlns="http://www.w3.org/2000/svg" width="1050" height="690" font-family="Helvetica,Arial,sans-serif"><rect width="100%" height="100%" fill="#f8fafc"/>']
label(43,47,'Energy remaining near the center',31,weight=700)
label(43,78,'Original rule   /   Energy within radius 25 as a fraction of initial total energy   /   1,000-unit means',18)
teal='#007e79'; blue='#4255c7'; red='#b95121'
for x,c,s in [(44,teal,'J38'),(159,blue,'J44'),(270,red,'J44 missed by charge detector  ·  individual samples')]:
    path([(x,114),(x+26,114)],c,5);label(x+36,120,s)
j38=json.loads(Path('../../round442/box/snapshot.jsonl').read_text().splitlines()[0])[1]
j44=[json.loads(l) for l in open('j44.jsonl') if l.strip()][1:]
with tarfile.open('../../round444/radiation/data/runs.tar.gz') as f:
    radial=[]
    for b in ['1.0','1.2']:
        r=[list(map(float,l.split())) for l in list(f.extractfile('long_'+b+'_far.txt'))[1:]]
        radial.append([(t,e/r[0][4]) for t,e,*_ in r])
periodic=[[(r[0],r[4][0][7]/j38[0][2]) for r in j38 if r[4]],[(r['t'],r['Ec25']/j44[0]['E']) for r in j44 if 'nl' in r]]
for i,series in enumerate([periodic,radial]):
    x0=83+i*505
    def X(t):return x0+t*.0205
    def Y(v):return 520-v*320
    label(x0,171,['Periodic cube, pinned','Outgoing radial waves, unpinned'][i],21,weight=700)
    for k in range(6):
        y=Y(k/5)
        path([(x0,y),(x0+410,y)],'#d6e0ea',1)
        label(x0-49,y+5,str(k*20)+'%',14)
    for k in range(5):label(X(k*5000)-10,545,str(k*5),15)
    label(x0+115,573,'Time (thousands)',16)
    if not i:
        for r in j44:
            if r.get('nl')==0:svg(f'<circle cx="{X(r["t"])}" cy="{Y(r["Ec25"]/j44[0]["E"])}" r="2.6" fill="{red}" opacity=".7"/>')
    for pairs,c in zip(series,[teal,blue]):
        path([(X(t+500),Y(mean(e for s,e in pairs if t<=s<t+1000))) for t in range(0,20000,1000) if pairs[-1][0]>=t+1000],c,4)
label(42,620,'The radial calculation enforces spherical symmetry. The cube also differs in spacing, noise and initial relaxation.',17)
label(42,650,'These comparisons cannot isolate a boundary effect. A missed detection means the charge threshold failed.',17)
svg('</svg>')
Path('energy.svg').write_text(''.join(out))
