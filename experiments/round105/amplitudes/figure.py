from pathlib import Path
import json,math
data=json.loads(Path('results.json').read_text())['series']
v=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1400 898" width="1400" height="898">','<rect width="1400" height="898" fill="#faf9f5"/>']
ink='#132c43';gray='#617588'
colors=['#0e7167','#536d88','#c04426']
def label(x,y,t,size=22,c=ink,weight=400,a='start'):
 v.append(f'<text font-family="Helvetica Neue, Helvetica, Arial, sans-serif" x="{x}" y="{y}" font-size="{size}" fill="{c}" font-weight="{weight}" text-anchor="{a}">{t}</text>')
def rect(x,y,w,h,c):
 v.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}"/>')
label(52,67,'Two waves can lose the same amount for different reasons',41,ink,700)
label(54,112,'First-harmonic action in the moving core, measured as a percentage of the initial action across the whole box.',24)
label(54,154,'14,464 ticks   •   500 × 500 × 1,000 spatial sites   •   Varying the launch amplitude only',21,gray)
for x,t,c in zip([173,535,982],['Remaining in the core','Net outward transport','Net nonlinear loss'],colors):
 rect(x,192,25,25,c);label(x+38,214,t,23,ink,600)
label(145,265,'Amplitude',19,gray,500,'end')
for j,r in enumerate(data):
 y=277+74*j
 label(145,y+34,str(r['amp']),25,ink,600,'end')
 a=r['last_action'];b=math.fsum(q['net'] for q in r['quarters']);d=-math.fsum(q['source'] for q in r['quarters'])
 assert abs(a+b+d-r['series'][0]['core'])<1e-10 and min(a,b,d)>0
 x=172
 for val,col in zip([a,b,d],colors):
  w=11.25*val*100
  rect(x,y,w,51,col)
  if w>80:label(x+w/2,y+34,f'{val*100:.1f}%',23,'#ffffff',600,'middle')
  else:label(1281,y+34,f'{val*100:.1f}%',22,col,600)
  x+=w
label(172,666,'Each bar sums to 97.7%. The remaining 2.3% was already outside the core at launch.',21,gray)
rect(52,697,1286,1,'#aabac4')
label(52,745,'At amplitudes 50 and 80, about 14% of the initial action remains in the core.',28,ink,700)
label(52,792,'Transport accounts for nearly the entire loss at 50. At 80 the nonlinear source accounts for most of it.',23,gray)
label(52,835,'These are signed action balances for one counter harmonic. They cannot measure the total energy of a particle.',22,gray)
Path('amplitude.svg').write_text('\n'.join(v+['</svg>'])+'\n')
