import csv,numpy as np
from pathlib import Path
out=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1050 705"><rect width="1050" height="705" fill="white"/>']
def label(x,y,s,size=14,c='#193047',bold=400,anc='start'):
 out.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{c}" font-weight="{bold}" text-anchor="{anc}" font-family="Arial,sans-serif">{s}</text>')
def line(x,y,u,v,c='#dbe4ea',w=1,dash=''):
 out.append(f'<path d="M{x} {y}L{u} {v}" stroke="{c}" stroke-width="{w}" stroke-dasharray="{dash}"/>')
def dot(x,y,c,rad):
 out.append(f'<circle cx="{x}" cy="{y}" r="{rad}" fill="{c}"/>')
a,b,c='#076f78','#b14d17','#665293'
from response import all_amplitudes
from empirical import J
ym,y0,yh,yp=all_amplitudes('calibrated')[:,:,1]
label(50,54,'The clock retains the sign of the outer wave',29,bold=700)
label(50,88,'Late clock shift in ppm at separation 260, averaged over five internal translations',17)
dot(62,123,a,6);label(77,129,'Measured',16)
line(228,123,253,123,b,3);label(266,129,'Quadratic with linear term',16)
line(532,123,556,123,c,3,'5 4');label(567,129,'Even quadratic from amplitudes 0 and 1',16)
x=lambda l:130+380*(l+1)
y=lambda v:180+370*(.4-v)/1.2
for u in np.arange(-.8,.41,.2):
 line(104,y(u),918,y(u),'#99aebb' if abs(u)<.01 else '#e2e9ef')
 label(90,y(u)+5,str(round(u,1)) if abs(u)>.01 else '0',15,anc='end')
for l in [-1,-.5,0,.5,1]:
 label(x(l),582,str(l),16,anc='middle')
for fc,col,dash in [(lambda t:y0.mean()+.5*(yp-ym).mean()*t+(.5*(yp+ym)-y0).mean()*t*t,b,''),(lambda t:y0.mean()+(yp-y0).mean()*t*t,c,'8 5')]:
 d=' '.join(f'{x(t)},{y(fc(t))}' for t in np.linspace(-1,1,201))
 out.append(f'<polyline points="{d}" fill="none" stroke="{col}" stroke-width="3" stroke-dasharray="{dash}"/>')
for l,obs in [(-1,ym),(0,y0),(.5,yh),(1,yp)]:
 dot(x(l),y(obs.mean()),a,6)
 label(x(l)+14,y(obs.mean())-11,f'{obs.mean():+.3f}',16,a,700)
label(510,622,'Initial amplitude multiplier for the partners’ outer k = ±1 wave',18,anc='middle')
label(510,665,'The signed curve uses −1, 0 and 1. Its prediction at 0.5 agrees within 0.000001 ppm on this grid.',16,anc='middle')
out.append('</svg>')
Path('signed.svg').write_text(''.join(out))
