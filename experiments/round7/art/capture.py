from pathlib import Path
import json
p=Path(__file__).resolve()
r=json.loads((p.parents[2]/'round57/slab/results.json').read_text())
r=[q for q in r if q['stats']['mode']==0 and q['stats']['N']==1000 and q['stats']['t']>=180]
v=['<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="710" viewBox="0 0 1200 710"><rect width="1200" height="710" fill="#f3f7f6"/>']
def txt(x,y,t,size=25,c='#18324a',w=400,a='start'):
 v.append(f'<text x="{x}" y="{y}" font-family="Arial" font-size="{size}" fill="{c}" font-weight="{w}" text-anchor="{a}">{t}</text>')
def line(x,y,X,Y,c='#c2d2d7',w=2):
 v.append(f'<path d="M{x} {y} L{X} {Y}" stroke="{c}" stroke-width="{w}"/>')
def dot(x,y,c):
 v.append(f'<circle cx="{x}" cy="{y}" r="8" fill="{c}"/>')
txt(42,57,'Where is the product signal when the answer is correct?',36,w=700)
txt(42,106,'Share of the projected squared signal inside the moving window, by second operand')
colors=['#00756a','#b54b2b']
for i,l in enumerate(['+1 or −1','+2 or −2']):
 dot(160+270*i,156,colors[i]);txt(182+270*i,164,l,25,colors[i],700)
def X(t):return 144+(t-36)*10.4
def Y(y):return 541-335*y
for i in range(5):
 x=Y(i/4);line(139,x,1025,x,'#7393a1' if i==2 else '#c2d2d7',3 if i==2 else 1)
 txt(121,x+8,f'{i*25}%',22,a='end')
for z in r:
 t=z['stats']['t']//5
 txt(X(t),575,t,23,a='middle')
 assert z['stats']['hits']==25
 for a in [1,2]:
  g=[q['share'] for q in z['rows'] if q['a'] in (a,5-a)]
  assert max(g)-min(g)<1e-7
  y=Y(min(g));dot(X(t),y,colors[a-1])
  if t==120:txt(X(t)+20,y+8,f'{100*min(g):.1f}%',24,colors[a-1],700)
txt(580,616,'Elapsed time after the second input',24,a='middle')
txt(42,674,'All 25 products decoded at every time shown. Ten fell below 50% at the last two checks.',24)
p.with_suffix('.svg').write_text(''.join(v)+'</svg>')
