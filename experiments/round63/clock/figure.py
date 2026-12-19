import json
from pathlib import Path
items=['<svg xmlns="http://www.w3.org/2000/svg" width="1320" height="650" viewBox="0 0 1320 650"><rect width="1320" height="650" fill="#fcfbf5"/>']
def label(x,y,s,size=19,color='#152f3a',anchor='start',weight=400):
 items.append(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{color}" text-anchor="{anchor}" font-family="Helvetica,Arial,sans-serif">{s}</text>')
def cell(x,y,w,h,c):
 items.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="5" fill="{c}"/>')
data=json.loads(Path("results.json").read_text())['runs']
assert len(data)==18
label(36,53,"How much can a moving wave tell us?",37,weight=700)
label(36,91,"Each column follows the same eight phase settings, written within radius 8. Solid cells pass every required check.",21)
for i,s in enumerate([25,38,47]):
 x=328+298*i
 cell(x,122,284,44,'#223e50')
 label(x+142,151,'Launch speed 0.'+str(s),22,'#ffffff','middle',600)
 for j,d in enumerate(['W','X','Diag.']):
  label(x+46+j*96,192,d,19,'#112f42','middle',600)
for j,text in enumerate(['Binary sign','Eight phase classes','Fine phase','Mean clock rates','Local clock rates']):
 label(36,272+56*j,text,22,weight=600)
label(36,224,'Write time',19)
label(1250,224,'Pass',19,anchor='middle')
tot=[0]*5
for i,p in enumerate(data):
 x=328+298*(i//6)+48*(i%6)
 label(x+22,224,p['age']//5,18,anchor='middle')
 y=[r for r in p['records'] if r['R']==8]
 m=[r['metrics']['projected']['late'] for r in y]
 z=[q for q in json.loads(Path('drift.json').read_text()) if q['R']==8 and (q['s'],q['d'],q['age'])==(p['s'],p['d'],p['age'])]
 assert len(z)==8
 for j,yes in enumerate([all(t['sign_pass'] for t in m if t['sign_pass']!=None),all(t['all8'] for t in m),all(t['fine'] for t in m),all(t['slopes']['projected']['passes'] for t in y),all(max(t['local'])<.001 for t in z)]):
  tot[j]+=yes
  cell(x,240+56*j,44,46,'#00796a' if yes else '#efdacd')
  if not yes: label(x+22,270+56*j,'×',24,'#984010','middle')
for j,t in enumerate(tot):
 label(1250,272+56*j,str(t)+'/18',22,anchor='middle',weight=600)
label(36,553,'First three rows cover every tick from +96 to +120. Binary uses only the two opposite settings.',20)
label(36,585,'Fine phase requires RMS below 0.10 rad and peak at most 0.20 rad. Mean rates use a 120-unit fit.',20)
label(36,617,'Local rates check every sliding 20-unit fit against the same 0.1% tolerance. This last test is exploratory.',20)
Path('clock.svg').write_text('\n'.join(items+['</svg>'])+'\n')
