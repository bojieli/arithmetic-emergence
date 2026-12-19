import json
from pathlib import Path
data=json.loads(Path('results.json').read_text())
s=['<svg xmlns="http://www.w3.org/2000/svg" width="1100" height="425" viewBox="0 0 1100 425"><rect width="1100" height="425" rx="20" fill="#102d40"/>']
def label(x,y,t,n=24,c='#fcfffa',a='start'):
 s.append(f'<text x="{x}" y="{y}" fill="{c}" font-family="Arial" font-size="{n}" text-anchor="{a}">{t}</text>')
label(38,54,'How long does the product remain readable?',38)
label(38,98,'Correct nonzero products out of 16, measured in one evolving field',26,'#b4d9e3')
label(38,156,'Half-width',23,'#b4d9e3')
for j,t in enumerate((1,2,3,4,6,8,12,18,24,36,48,60)):
 x=224+j*73
 label(x,156,t,23,'#b4d9e3','middle')
 for i,L in enumerate((10,25,50)):
  y=172+57*i
  if j==0:label(38,y+33,str(L)+' sites')
  n=sum(v['correct'] and v['a']*v['b']>0 for v in data[str((L,t))])
  color={0:'#2c495c',4:'#f6aa87',8:'#ffd694',16:'#75e2bf'}[n]
  s.append(f'<rect x="{x-33}" y="{y}" width="66" height="48" rx="7" fill="{color}"/>')
  label(x,y+33,n,25,'#102d40' if n else '#d6e7eb','middle')
label(38,387,'Columns show sampled ticks after the second input. The time gaps vary.',24,'#c1dbe4')
Path('interval.svg').write_text(''.join(s)+'</svg>')
