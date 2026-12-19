from pathlib import Path
import json
r=json.load(open('../axial/results.json'))
s=['<svg xmlns="http://www.w3.org/2000/svg" width="1160" height="610" viewBox="0 0 1160 610"><rect width="1160" height="610" fill="#102d40" rx="18"/>']
def text(x,y,t,n=23,c='#d0e4ec',a='start'):
 s.append(f'<text x="{x}" y="{y}" font-family="Arial" font-size="{n}" fill="{c}" text-anchor="{a}">{t}</text>')
def line(x,y,X,Y,c,w):
 s.append(f'<path d="M{x},{y} L{X},{Y}" stroke="{c}" stroke-width="{w}" />')
text(38,55,'Can two waves at the same speed accelerate differently?',37,'white')
text(38,99,'Speed 0.68   •   Acceleration along the path, divided by coupling × field gradient',24)
def x(v):return 680+4300*v
for k in [-.1,-.05,0,.05,.1]:
 line(x(k),135,x(k),483,'#92b7c7' if k==0 else '#325366',3 if k==0 else 1)
 text(x(k),517,str(k),21,a='middle')
for i,(t,v,c) in enumerate([('Reference',.0752,'#fec260')]+[('Wave '+str(j),next(d['symplectic']['coeff'] for d in r if d['r']==j and d['v']==.68 and d['branch']=='L' and d['width']==20 and d['gamma']==.001 and d['grad']==.0001),'#55e6bf') for j in [1,2]]):
 y=197+115*i
 text(44,y+9,t,29,'white')
 line(x(0),y,x(v),y,c,14)
 text(x(v)+(16 if v>0 else -16),y+8,f'{v:+.4f}'.replace('-','−'),26,c,'start' if v>0 else 'end')
text(40,575,'Weak prescribed gradient   •   Two internal oscillations   •   Long-wavelength branch',23)
Path('art/axial.svg').write_text(''.join(s)+'</svg>')
