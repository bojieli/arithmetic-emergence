import json,math
from pathlib import Path
cases=json.loads(Path('results.json').read_text())
larger=json.loads(Path('refinement.json').read_text())['records']
ls=json.loads(Path('projected.json').read_text())['cases']
assert len(cases)==len(larger)==len(ls)==6
items=['<svg xmlns="http://www.w3.org/2000/svg" width="1120" height="570" viewBox="0 0 1120 570"><rect width="1120" height="570" fill="#fcfbf5"/>']
def text(x,y,s,size=19,weight=400,color='#142e3a',anchor='start'):
 items.append(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" font-family="Arial,Helvetica,sans-serif" fill="{color}" text-anchor="{anchor}">{s}</text>')
def line(x,y,u,v,c,w=1):
 items.append(f'<line x1="{x}" y1="{y}" x2="{u}" y2="{v}" stroke="{c}" stroke-width="{w}"/>')
text(35,52,'Predicting the phase of an axial wave',36,700)
text(35,95,'More modes improve the weak-field prediction',22,600)
text(35,123,'Worst angular error against the 3D first variation',18)
def y(v):return 157-41*math.log10(v)
for i in [0,1,2,3,4,5,6,7]:
 text(116,y(10**-i)+6,f'10^{ -i } rad' if i else '1 rad',16,400,anchor='end')
 line(125,y(10**-i),555,y(10**-i),'#d0d4ce')
for i,k in enumerate([8,24,48,96,192]):
 records=([p['projection'][str(k)] for p in cases] if k<192 else [p['projection'] for p in larger])
 v=max(r['full']['peak'] for r in records)
 a,b=140+97*i,y(v)
 if i:line(x0,y0,a,b,'#017969',3)
 items.append(f'<circle cx="{a}" cy="{b}" r="7" fill="#017969"/>')
 text(a,475,str(k)+(' *' if k==192 else ''),17,500,anchor='middle')
 x0,y0=a,b
text(130,510,'Modes before writing, doubled afterward',18)
text(589,95,'The initial shape also matters',22,600)
text(589,123,'Worst phase error against the nonlinear wave',18)
for i,(label,vals) in enumerate([('Stationary launch, matched',[r['matched'] for p in cases for r in p['records']]),('Gaussian launch, peak matched',[r['transfer'] for p in cases for r in p['records']]),('Gaussian launch, least squares *',[r for p in ls for r in p['targets']])]):
 u=max(r['full']['peak'] for r in vals)
 text(589,184+110*i,label,20,500)
 line(589,215+110*i,589+600*u,215+110*i,'#017969' if i!=1 else '#be5123',19)
 text(609+600*u,221+110*i,f'{u:.3f} rad',18)
text(589,490,'The same 96 modes were used before writing',17)
text(589,512,'for all three comparisons on the right.',17)
text(35,550,'* These calculations were added after inspecting the primary predictions. Each maximum covers six launch conditions.',17)
Path('modes.svg').write_text('\n'.join(items+['</svg>'])+'\n')
