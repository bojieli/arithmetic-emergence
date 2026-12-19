"""Draw the paired-clock test counts from stored predictions and measurements."""
import json,math
from pathlib import Path
def draw(data):
 assert data['complete']
 a=[]
 def rect(x,y,w,h,c,rx=0):a.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}" rx="{rx}"/>')
 def text(x,y,s,size=19,c='#15324b',anchor='start',weight=400):
  a.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="Arial, sans-serif" font-size="{size}" fill="{c}" font-weight="{weight}">{s}</text>')
 a.append('<svg width="1440" height="940" viewBox="0 0 1440 940" xmlns="http://www.w3.org/2000/svg" role="img"><title>Joint carrier and tag rate outcomes by write radius and launch speed</title>')
 rect(0,0,1440,940,'#f8fafb')
 text(55,66,'Can one measured speed predict two clock rates?',40,weight=700)
 text(55,110,'Each cell tests the two written signs. A sign passes only if both clock rates meet the 0.1% criterion.',23)
 palette=['#c85a34','#00806a','#c6cfd8']
 for i,name in enumerate(['Rate test failed','Both rates passed','Signal check failed']):
  x=55+300*i
  rect(x,139,20,20,palette[i],4);text(x+31,156,name,19)
 text(60,275,'Direction',20,weight=700)
 text(173,275,'Speed',20,weight=700)
 for n,method in enumerate(['kinematic','contracted']):
  x=282+554*n
  name=['Kinematic slowing','Lattice with Gaussian overlap'][n]
  text(x+263,218,name,25,anchor='middle',weight=700)
  for k,R in enumerate([4,5,6,8,10]):text(x+105*k+50,275,f'R = {R}',20,anchor='middle',weight=700)
  groups={};rows=sorted(data['runs'],key=lambda p:(p['axis'],p['nominal']))
  for j,p in enumerate(rows):
   y=294+43*j+10*(j//4)
   if n==0:
    if j%4==0:text(60,y+94,['W','X','Diagonal'][j//4],21,weight=700)
    text(201,y+27,f"{p['nominal']/100:.2f}",21,anchor='middle')
   for q in p['cases']:
    if q['j']<2:continue
    k=[4,5,6,8,10].index(q['R'])
    index=2 if not q['usable'] else int(q['threshold'][method])
    groups[index]=groups.get(index,0)+1
    xx=x+105*k+(q['j']-2)*49
    rect(xx,y,47,37,palette[index],4)
    text(xx+23.5,y+26,'+' if q['j']==2 else '−',22,'#fff' if index<2 else '#546877','middle',700)
  text(x+263,875,f"{groups.get(1,0)} of 120 passed   ·   {groups.get(2,0)} unusable",22,anchor='middle',weight=700)
 text(55,920,'Speed is the launch setting. Predictions use the measured prewrite speed. R is the radius of the write.',19)
 a.append('</svg>')
 Path('outcomes.svg').write_text('\n'.join(a)+'\n')
if __name__=='__main__':draw(json.loads(Path('results.json').read_text()))
