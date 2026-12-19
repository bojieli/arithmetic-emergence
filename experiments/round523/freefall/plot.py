from pathlib import Path
import numpy as np
out=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1020 720"><rect width="1020" height="720" fill="white"/>']
def label(x,y,s,size=14,c='#193047',bold=400,anc='start'):
 out.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{c}" font-weight="{bold}" text-anchor="{anc}" font-family="Arial,sans-serif">{s}</text>')
def line(x,y,u,v,c='#dbe4ea',w=1):
 out.append(f'<path d="M{x} {y}L{u} {v}" stroke="{c}" stroke-width="{w}"/>')
def curve(x,y,c,w=3,dash=''):
 pts=' '.join(f'{a:.1f},{b:.2f}' for a,b in zip(x,y))
 out.append(f'<polyline points="{pts}" stroke="{c}" fill="none" stroke-width="{w}" stroke-dasharray="{dash}"/>')
label(50,47,'How the choice of simultaneity changes the measured shape',27,bold=700)
label(50,79,'B falling toward A from separation 220. Real part of the quadrupole W₂ / W₀ at radius 40.',17)
cols=['#c35816','#097b83','#493c91']
for j,n in enumerate(('Lab slice','Comoving slice','Local tidal prediction')):
 x=65+260*j; line(x,111,x+35,111,cols[j],4);label(x+42,116,n,16)
t=np.arange(400,1081)
X=lambda u:92+(u-400)*1.29
Y=lambda v:184-1600*v
for u in [400,500,600,700,800,900,1000,1080]:
 line(X(u),139,X(u),382)
 label(X(u),404,str(u),15,anc='middle')
for v in [-.12,-.09,-.06,-.03,0,.03]:
 line(92,Y(v),X(1080),Y(v),'#95a5b3' if v==0 else '#dbe4ea')
 label(80,Y(v)+6,'%.2f'%v,15,anc='end')
a=np.load('data/w_a_220_0_reverse_2_0.05_1100.npz')
z=np.load('../tide/pred_220_1.452590_4_2_0.05.npz')['z'][t]
for i,m in enumerate(('lab','boost')):
 y=(a[f'{m}_64_2']/a[f'{m}_64_0'])[:,1].real
 curve(X(t),Y(y),cols[i],4)
curve(X(t),Y((z[:,1,1]/z[:,1,0]).real),cols[2],2,'6 5')
label(955,432,'Time',14,anc='end')
label(55,470,'What remains of the timing discrepancy?',22,bold=700)
label(55,500,'RMS of nine mean offsets in ppm of isolated B. Logarithmic scale.',16)
X=lambda v:362+190*np.log10(v/.01)
for v in (.01,.1,1,10):
 line(X(v),518,X(v),665);label(X(v),690,str(v),15,anc='middle')
nums=[list(map(float,row.split()[2:6])) for row in Path("compare.txt").read_text().splitlines()[1:10]]
obs=np.array(nums)
rms=np.sqrt(np.mean((obs[:,0,None]-np.column_stack([np.zeros(9),obs[:,1:]]))**2,axis=0))
for i,(tag,val) in enumerate(zip(('Before finite-size correction','Even angular modes','Add odd angular modes','Include translation'),rms)):
 y=540+37*i
 label(58,y+4,tag,16)
 line(X(.01),y,X(val),y,'#d76a27' if i==0 else '#117a82',8)
 label(X(val)+10,y+5,'%.3f'%val,15)
out.append('</svg>')
Path('timing.svg').write_text(''.join(out))
