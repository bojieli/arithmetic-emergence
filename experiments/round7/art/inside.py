from pathlib import Path
import json
p=Path(__file__).resolve()
rows=json.loads((p.parents[2]/'round60/erase/results.json').read_text())
v=['<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="560" viewBox="0 0 1200 560"><rect width="1200" height="560" fill="#f3f7f6"/>']
def txt(x,y,t,size=25,c='#18324a',w=400,a='start'):
 v.append(f'<text x="{x}" y="{y}" font-family="Arial" font-size="{size}" fill="{c}" font-weight="{w}" text-anchor="{a}">{t}</text>')
def line(x,y,X,Y,c='#c2d2d7',w=2):
 v.append(f'<path d="M{x} {y} L{X} {Y}" stroke="{c}" stroke-width="{w}"/>')
txt(40,58,'Which part of the disturbance preserves the answer?',36,w=700)
txt(40,110,'Correct products out of 25, nine time units after the intervention')
r,=[q for q in rows if q['t']==45]
for i,(key,label) in enumerate([('base','Original field'),('inner','Keep the inside'),('outer','Keep the outside')]):
 n=sum(z[key]['ok'] for z in r['rows'])
 color='#00756a' if n==25 else '#ad4829'
 y=187+i*89
 txt(42,y+8,label,28,w=700)
 for j in range(25):
  v.append(f'<rect x="{340+j*29}" y="{y-20}" width="23" height="35" rx="3" fill="{color if j<n else "#d3dddf"}"/>')
 txt(1090,y+9,n,30,color,700)
line(40,424,1150,424)
txt(40,476,'Each intervention restored the complementary region to the undisturbed carrier.',24)
txt(40,516,'The two separate signals opposed each other in all eight original errors.',24)
p.with_suffix('.svg').write_text(''.join(v)+'</svg>')
