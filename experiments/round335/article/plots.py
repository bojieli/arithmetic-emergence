from pathlib import Path
import json,math
def svg(name,head,sub,draw):
 s=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 455" font-family="Arial" fill="#123547"><rect width="1000" height="455" rx="18" fill="#f2f7f8"/>']
 def label(x,y,t,size=22,c='#123547',a='start',weight=400):
  s.append(f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{a}" font-weight="{weight}" fill="{c}">{t}</text>')
 label(34,46,head,31,weight=700);label(34,83,sub,21)
 draw(label,s);Path('art/'+name+'.svg').write_text(''.join(s)+'</svg>')
teal='#006f69';orange='#ad441e'
def clock(label,s):
 for i,(caption,n) in enumerate([('Lorentz boost at 0.20',8),('Lorentz boost at 0.35',9),('Momentum shift at 0.35',0)]):
  y=154+i*96
  label(37,y+8,caption,25,weight=700)
  for j in range(9):
   x=410+53*j
   s.append(f'<circle cx="{x}" cy="{y}" r="17" fill="{teal if j<n else "#e4cabd"}"/>')
  label(950,y+8,str(n)+'/9',25,a='end',weight=700)
 label(37,420,'Each row measures one moving wave at nine positions. Speeds are in simulation units.',21)
svg('clocktest','Which moving waves passed the clock test?','The same stationary clock calibrated all nine positions. Teal dots count passes.',clock)
def sensors(label,s):
 for i,(x,y,t) in enumerate([(267,138,'North'),(267,354,'South'),(101,246,'West'),(433,246,'East')]):
  s.append(f'<path d="M267 246 L{x} {y}" stroke="#668ba4" stroke-width="4"/><circle cx="{x}" cy="{y}" r="15" fill="{teal}"/>')
  label(x,y+43,t,21,a='middle')
 s.append(f'<circle cx="267" cy="246" r="15" fill="{orange}"/>')
 label(290,222,'Center',20,orange)
 for i,(t,b) in enumerate([('Opposite pairs','Agreement within 0.00038%'),('Center alone','0.00913 instead of zero'),('Center with revised stress','0.0000000437')]):
  y=147+105*i
  label(536,y,t,24,teal if not i else orange,weight=700)
  label(536,y+40,b,23)
svg('sensors','Two measurements of the same wave','A difference of opposite-pair averages cancels a signal shared by both pairs.',sensors)
def windows(label,s):
 for i,(name,capt,value) in enumerate([('Fixed duration','Original propagation','0.00184%'),('Long duration','Original propagation','16.995%'),('Long duration','Revised propagation','0.000463%')]):
  y=135+i*95
  label(38,y+24,name,24,weight=700)
  label(38,y+55,capt,21)
  length=63*max(1,math.log10(float(value[:-1]))+5)
  s.append(f'<rect x="358" y="{y+6}" width="{length}" height="34" rx="5" fill="{orange if i==1 else teal}"/>')
  label(950,y+33,value,25,a='end',weight=700)
 for i in range(7):
  x=358+63*i
  s.append(f'<path d="M{x} 120V385" stroke="#839baa" stroke-opacity=".45" stroke-dasharray="3,4"/>')
  if i%2==0:label(x,424,['0.00001%','0.001%','0.1%','10%'][i//2],18,a='middle')
svg('windows','What happens when we listen longer?','Relative error in the complex wave signal for the narrow cone and extended detector at n = 128.',windows)
