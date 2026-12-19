from pathlib import Path
import math,json
D=json.loads(Path('results.json').read_text())['runs']
v=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1360 872" width="1360" height="872">','<rect width="1360" height="872" fill="#faf9f5"/>']
ink='#132c43';teal='#017268';salmon='#c04426';gray='#617588'
def label(x,y,t,size=22,c=ink,weight=400,a='start'):
 v.append(f'<text font-family="Helvetica Neue, Helvetica, Arial, sans-serif" x="{x}" y="{y}" font-size="{size}" fill="{c}" font-weight="{weight}" text-anchor="{a}">{t}</text>')
def line(x,y,x1,y1,c,w=1,dash=''):
 v.append(f'<path d="M{x} {y} L{x1} {y1}" stroke="{c}" stroke-width="{w}" stroke-dasharray="{dash or "none"}"/>')
def curve(x,y,c,w=3):
 d=' '.join(('M' if not j else 'L')+f'{a:.2f},{b:.2f}' for j,(a,b) in enumerate(zip(x,y)))
 v.append(f'<path fill="none" stroke="{c}" stroke-width="{w}" d="{d}"/>')
label(55,62,'Why does the concentrated wave slow down?',43,ink,700)
label(56,104,'A change in phase per lattice step accounts for most of the decrease in speed.',26)
label(57,152,'Amplitude 70   •   Width 9.5   •   500 × 500 × 1,000 spatial sites   •   Five counter values',21,gray)
label(105,221,'Measured phase per axial site',26,ink,700)
label(769,221,'Mean speed per quarter',26,ink,700)
def points(i):
 l=Path(f'packet{i}.txt').read_text().splitlines()
 return [math.atan2(float(z[3]),float(z[2])) for z in map(str.split,l) if z[0]=='gradient']
x0=104;x1=625
def qy(z):return 601-(z-.11)*6000
def vy(z):return 601-(z-.16)*6000
for j in range(6):
 for x,y,n in [(x0,qy,.11),(770,vy,.16)]:
  z=n+j*.01
  line(x,y(z),x+520,y(z),'#ccd5da')
  label(x-11,y(z)+7,f'{z:.2f}',19,gray,400,'end')
for j in range(5):
 label(x0+130*j,637,str(round(361.6*j)),18,gray,400,'middle')
label(365,675,'Elapsed model time',21,gray,400,'middle')
for j in range(4):label(835+130*j,637,str(j+1),20,gray,400,'middle')
label(1030,675,'Quarter of the observation',21,gray,400,'middle')
for i,c in [(0,gray),(1,teal)]:
 q=points(i);curve([x0+520*j/904 for j in range(905)],list(map(qy,q)),c,3.6)
label(117,283,'Weak control',20,gray,600)
label(350,562,'Strong packet',21,teal,600)
for i,(title,y,c,dash) in enumerate([('Fixed launch gradient',-.2111233,salmon,'9 5')]):
 line(770,vy(-y),1290,vy(-y),c,3,dash);label(780,vy(-y)-14,title,20,c,600)
a=D['1']['gradient']['quarters']
for j,u in enumerate(a):
 x=835+130*j
 line(x-34,vy(-u['observed']),x+34,vy(-u['observed']),ink,5)
 v.append(f'<circle cx="{x}" cy="{vy(-u["predicted"])}" r="7" fill="{teal}" stroke="#faf9f5" stroke-width="2"/>')
line(785,556,820,556,ink,5);label(831,563,'Observed',19)
v.append(f'<circle cx="800" cy="585" r="7" fill="{teal}"/>');label(831,592,'Predicted from the measured gradient',19,teal)
line(55,713,1305,713,'#aabac4')
label(55,755,'In the final quarter the predicted speed is 0.1691. The measured speed is 0.1708.',26,ink,600)
label(55,799,'The calculation uses the observed field and a known dispersion relation. It leaves the cause of the change open.',21,gray)
label(55,836,'The outer damping layer did not clear the weak control. This test cannot establish isolation or long-term stability.',21,gray)
Path('gradient.svg').write_text('\n'.join(v+['</svg>'])+'\n')
