from pathlib import Path
import json
rows=json.loads(Path('results.json').read_text())
u='#d4e4ed';white='#ffffff';a='#4adac2';b='#ffb86b';base='#102d40'
s=[f'<svg xmlns="http://www.w3.org/2000/svg" width="1160" height="656" viewBox="0 0 1160 656"><rect width="1160" height="656" rx="18" fill="{base}"/>']
def txt(x,y,t,size=22,c=u,anchor='start'):
 s.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{c}" text-anchor="{anchor}" font-family="Arial">{t}</text>')
def line(x,y,z,w,c='#365369',k=2):
 s.append(f'<path d="M{x},{y} L{z},{w}" fill="none" stroke="{c}" stroke-width="{k}"/>')
def mark(x,y,r,c):
 s.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>')
txt(40,56,'Multiplication at the first encounter',38,white)
txt(42,99,'Two independent inputs. One field. The receiver measures a relative phase.',25)
line(535,140,535,535)
txt(42,166,'Example    3 × 4 = 2 modulo 5',25,white)
txt(42,209,'The second wave starts in row 4.',22,b)
for i in range(5):
 for j in range(5):
  x=99+80*i;y=251+j*47
  if j==0:txt(x,488,i,21,u,'middle')
  if i==0:txt(53,y+6,4-j,21,u,'middle')
  if i<4:line(x,y,x+80,y)
  if j<4:line(x,y,x,y+47)
  mark(x,y,7,'#7993a8')
for i in range(5):mark(99+80*i,251,12,b)
for y,dy,c in [(251,1,b),(439,-1,a)]:
 line(339,y,339,y+dy*64,c,5)
 s.append(f'<path d="M325 {y+dy*57} h28 l-14 {dy*21} z" fill="{c}"/>')
mark(339,439,12,a);mark(339,345,13,white)
txt(42,531,'The first starts in column 3, row 0.',22,a)
txt(574,166,'How far can the inputs be apart?',25,white)
txt(574,208,'Correct product and detection time',21)
for i in range(1,6):
 score=sum(v['correct'] for v in rows if v['code']==-10 and v['s']==i)
 y=211+i*52
 txt(610,y+7,2*i,22,u,'end')
 line(632,y,981,y,'#4e6980',21)
 line(632,y,632+349*score/275,y,a,21)
 txt(1001,y+7,f'{score} / 275',21,white)
txt(574,531,'Separation in rows, with noise of ±10⁻¹⁰',21)
line(40,560,1120,560)
txt(42,598,'All 1,375 readings passed without noise. Each additional step to the meeting point',23,white)
txt(42,630,'reduces the arriving amplitude by a factor of 25. Noise was added to the measured sums.',22)
Path('../../round7/art/meeting.svg').write_text(''.join(s)+'</svg>')
