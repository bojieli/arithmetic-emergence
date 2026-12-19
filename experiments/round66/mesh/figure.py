import json
from pathlib import Path
data=json.loads(Path('results.json').read_text())['4']
s=['<svg xmlns="http://www.w3.org/2000/svg" width="1120" height="500" viewBox="0 0 1120 500"><rect width="1120" height="500" rx="20" fill="#f0f5f5"/>']
def text(x,y,t,n=24,c='#123549',a='start'):
 s.append(f'<text x="{x}" y="{y}" fill="{c}" font-family="Arial" font-size="{n}" text-anchor="{a}">{t}</text>')
text(38,57,'Which inputs passed all three tests?',39)
text(38,100,'All 75 runs passed multiplication and mean clock rate. Color shows retention.',26)
for j,v in enumerate([.25,.35,.45]):
 X=103+350*j
 text(X+88,148,f'Launch speed {v}',25,'#15384a','middle')
 for k in range(5):
  text(X+k*42+18,185,k,22,'#356272','middle')
  text(X-20,218+k*42,k,22,'#356272','middle')
 text(X-47,184,'a / b',19)
 r=[x for x in data if x['v']==v]
 for a in r:
  color='#068672' if a['both'] else '#d6e1e6'
  x=X+42*a['b'];y=194+42*a['a']
  s.append(f'<rect x="{x}" y="{y}" width="37" height="37" rx="5" fill="{color}"/>')
  text(x+18,y+27,a['a']*a['b']%5,23,'white' if a['both'] else '#4e6576','middle')
 text(X+102,438,str(sum(a['both'] for a in r))+' of 25 retained',26,'#067766','middle')
text(38,480,'Cells show ab modulo 5. Green requires concentration at all 61 observations.',24)
Path('joint.svg').write_text(''.join(s)+'</svg>')
