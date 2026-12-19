from pathlib import Path
import json,math
def svg(name,head,sub,draw):
 s=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 455" font-family="Arial" fill="#123547"><rect width="1000" height="455" rx="18" fill="#f2f7f8"/>']
 def label(x,y,t,size=22,c='#123547',a='start',weight=400):
  s.append(f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{a}" font-weight="{weight}" fill="{c}">{t}</text>')
 label(34,46,head,31,weight=700);label(34,83,sub,21)
 draw(label,s);Path('art/'+name+'.svg').write_text(''.join(s)+'</svg>')
teal='#006f69';orange='#ad441e'
def bandwidth(label,s):
 rows=[line.split() for line in Path('../smooth/scores.txt').read_text().splitlines()[2:] if line.startswith('0 4 ')]
 def y(v):return 118-18*(math.log10(v)+5)
 for i in (5,7,9,11,13,15,17,19):
  h=y(10**(-i))
  s.append(f'<path d="M140 {h}h795" stroke="#c6d5de"/>')
  label(122,h+6,'10⁻'+str(i).translate(str.maketrans('0123456789','⁰¹²³⁴⁵⁶⁷⁸⁹')),20,a='end')
 for j,row in enumerate(rows): label(164+j*106,410,row[2],20,a='middle')
 for k,c in [(6,teal),(4,orange)]:
  points=[(164+j*106,y(abs(float(row[k])))) for j,row in enumerate(rows)]
  path=' '.join(f'{x},{v}' for x,v in points)
  s.append(f'<polyline points="{path}" fill="none" stroke="{c}" stroke-width="4"/>')
  for x,v in points:s.append(f'<circle cx="{x}" cy="{v}" r="6" fill="{c}"/>')
 label(540,139,'Changing the rule',21,teal,weight=700)
 label(520,275,'Changing the launch phase',21,orange,weight=700)
 label(530,440,'Grid refinement factor',20,a='middle')
svg('bandwidth','Which information survives finer spacing?','Mean field at time 0.8 with fixed physical wavelengths. Each grid line is a factor of 100.',bandwidth)
def order(label,s):
 for j,k in enumerate([1,2,3]):
  yy=155+j*98
  label(42,yy+9,'k = '+str(k),25,teal,weight=700)
  for x in range(9):
   h=165+x*67
   z=x*k%9
   c=orange if z==0 else teal
   s.append(f'<circle cx="{h}" cy="{yy}" r="24" fill="{c}"/>')
   label(h,yy+8,z,24,'white','middle')
  label(777,yy+8,'Period '+str(9//math.gcd(9,k)),23)
 label(38,424,'The third row returns to zero three times. That repetition changes the measured response.',21)
svg('order','Why did the prediction fail for nine states?','Each step adds k to the counter and keeps the remainder after division by nine.',order)
