from pathlib import Path
import json,math
def svg(name,head,sub,draw):
 s=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 455" font-family="Arial" fill="#123547"><rect width="1000" height="455" rx="18" fill="#f2f7f8"/>']
 def label(x,y,t,size=22,c='#123547',a='start',weight=400):
  s.append(f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{a}" font-weight="{weight}" fill="{c}">{t}</text>')
 label(34,46,head,31,weight=700);label(34,83,sub,21)
 draw(label,s);Path('art/'+name+'.svg').write_text(''.join(s)+'</svg>')
teal='#006f69';orange='#ad441e'
def loops(label,s):
 for l in (0,1):
  y=125+155*l
  label(40,y+50,['Same direction','Alternating'][l],25,weight=700)
  for j in range(2):
   x=290+j*108
   s.append(f'<rect x="{x}" y="{y}" width="108" height="108" fill="white" stroke="#7795a0" stroke-width="3"/>')
   rev=l*j
   label(x+54,y+65,'−1'if rev else '+1',34,orange if rev else teal,'middle',700)
  label(566,y+48,['+1 + 1 = +2','+1 − 1 = 0'][l],34,teal if not l else orange,weight=700)
  label(566,y+86,['The rectangle advances twice.','The two changes cancel.'][l],22)
svg('corners','Can two identical cycle lengths predict multiplication?','Each square visits all five counter labels. Both loops use the same direction of traversal.',loops)
def pulse(label,s):
 for i in range(5):
  x=74+177*i;y=197
  for j in range(5):
   h=y+12*j
   s.append(f'<circle cx="{x+24*j}" cy="{y}" r="10" fill="{teal if j==i else orange if j==(i+1)%5 else "#c5d6dc"}"/>')
  label(x+48,155,'Route '+str(i+1),22,a='middle')
 label(500,261,'Every label receives one positive pulse and one equal negative pulse.',24,a='middle')
 for j in range(5):
  x=296+102*j
  label(x,324,'+1 − 1',23,teal,'middle')
  label(x,367,'0',30,a='middle',weight=700)
 label(500,424,'Sum of the five arrivals at each label',22,a='middle')
svg('paths','Why the counter signal disappears','The colored dots mark opposite pulses. The five columns within each route are counter labels.',pulse)
def scales(label,s):
 for i,labeltext in enumerate(('Long waves require D > 2','Short waves require D &lt; 4')):
  label(34,198+89*i,labeltext,24,weight=700)
 for i,d in enumerate(range(1,6)):
  x=447+111*i
  label(x,137,'D = '+str(d),23,a='middle')
  for j,yes in enumerate((d>2,d<4)):
   y=164+89*j
   s.append(f'<rect x="{x-51}" y="{y}" width="102" height="53" rx="8" fill="{teal if yes else "#e5d1c6"}"/>')
   label(x,y+34,'Finite'if yes else 'Diverges',20,'white'if yes else '#84300f','middle')
 label(34,368,'Only D = 3 passes both conditions for this choice of source and measurement.',23,teal,weight=700)
 label(34,416,'Smoothing the source or measuring gradients changes the conditions.',22)
svg('finite','Which dimensions give a finite displacement?','Apply a neutral force at one point, then switch it off abruptly.',scales)
def angle(label,s):
 for i,(ang,v) in enumerate([('0.2',.999715545),('0.2 / √n',.963001404),('0.2 / n',.168924261),('0.2 / n³ᐟ²',.001585444)]):
  y=135+63*i
  label(180,y+25,ang,25,a='end')
  s.append(f'<rect x="218" y="{y}" width="585" height="32" fill="#dce8e9"/><rect x="218" y="{y}" width="{585*v}" height="32" fill="{teal if i<2 else orange}"/>')
  label(835,y+25,f'{v*100:.2f}%',23,weight=700)
 label(34,414,'The normalized conservation error was smaller than 0.000003 in all four cases.',22)
svg('near','A small conservation error can hide a large wave error','Driven amplitude as a percentage of the continuum prediction at n = 128. Angles in radians.',angle)
