import numpy as np,csv
from pathlib import Path
out=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1060 760"><rect width="1060" height="760" fill="white"/>']
def label(x,y,s,size=14,c='#193047',bold=400,anc='start'):
 out.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{c}" font-weight="{bold}" text-anchor="{anc}" font-family="Arial,sans-serif">{s}</text>')
def line(x,y,u,v,c='#dbe4ea',w=1):
 out.append(f'<path d="M{x} {y}L{u} {v}" stroke="{c}" stroke-width="{w}"/>')
def curve(x,y,c,w=3,dash=''):
 pts=' '.join(f'{a:.1f},{b:.2f}' for a,b in zip(x,y))
 out.append(f'<polyline points="{pts}" stroke="{c}" fill="none" stroke-width="{w}" stroke-dasharray="{dash}"/>')
def dot(x,y,c,rad):
 out.append(f'<circle cx="{x}" cy="{y}" r="{rad}" fill="{c}"/>')
c1,c2,c3='#c55718','#137d89','#6138a4'
label(48,48,'How B changes the reading of compact clock A',28,bold=700)
label(48,79,'Rate offsets in ppm after correcting for incident scalar, motion and a uniform reference',17)
for j,n in enumerate(('Initial B exterior','B exterior tapered','Neutral tidal prediction')):
 x=60+305*j;dot(x,115,[c1,c2,c3][j],6);label(x+16,120,n,16)
X=lambda u:158+218*(u+2.5)
for x in [-2.5,-2,-1.5,-1,-.5,0,.5,1]:
 line(X(x),144,X(x),327,'#94a8b8' if x==0 else '#dbe4ea',1.6)
 label(X(x),348,str(x),15,anc='middle')
with open('scores.csv') as source: rows=list(csv.DictReader(source))
a=np.load('data/b_220_0_uniform_2_0.05_1100.npz')
from evaluate import field,t,d,w,r
rest=np.load('data/a_0_0_rest_2_0.05_1100.npz')['phi'][t]
baseline=1e6*((a['phi'][t]-rest)@d/(rest@d)-w@field(a,0,64,1)[:,np.where(r==88)[0][0]])
with open('../../round511/shell/table.csv') as source:
 ab=[float(row['residual'])-baseline for row in csv.DictReader(source) if [row[k] for k in 'tag kind h dt side N step R'.split()]==['ab','reverse','2','0.05','0','64','1','88']]
for ix,(name,k0,k1,forecast) in enumerate([('AB','reverse','rad',.08926),('BAB','mirror','cut',.869099)]):
 y=186+93*ix;label(53,y+6,name,20,bold=700)
 for k,color,dy in ((k0,c1,-15),(k1,c2,15)):
    vals=ab if k=='reverse' else [float(row['matched']) for row in rows if [row[t] for t in 'kind partner R h dt N step'.split()]==[k,'b','88','2','0.05','64','1']]
    line(X(min(vals)),y+dy,X(max(vals)),y+dy,color,1.6)
    for val in vals:dot(X(val),y+dy,color,4)
    dot(X(np.mean(vals)),y+dy,color,7)
 line(X(forecast),y-34,X(forecast),y+34,c3,4)
label(55,386,'Small dots show five translations. Larger dots mark their mean. Tapering suppresses the initial k=±1 radiation.',15)
label(48,436,'Which part of the measured deformation follows the partner phase?',22,bold=700)
label(48,466,'Real part of W₂ / W₀ on A’s comoving sphere at radius 40, one B partner',16)
t0=np.arange(600,741)
X=lambda u:110+6.15*(u-600)
for x in range(600,741,20):
 line(X(x),516,X(x),694);label(X(x),716,str(x),15,anc='middle')
Z=[np.load(f'data/w_b_220_{j}_reverse_2_0.05_1100.npz') for j in [0,1,2,-2,-1]]
y=np.array([(q['boost_64_2']/q['boost_64_0'])[t0-400,1].real for q in Z])
zz=np.load('../tide/pred_220_0.908593_4_2_0.05.npz')['z'][t0,1]
pred=(zz[:,1]/zz[:,0]).real
lo=np.floor(min(y.min(),pred.min())*1e3)*1e-3;hi=np.ceil(max(y.max(),pred.max())*1e3)*1e-3
Y=lambda u:694-178*(u-lo)/(hi-lo)
for z in np.linspace(lo,hi,4):
 line(110,Y(z),X(740),Y(z));label(96,Y(z)+5,f'{z:.4f}',15,anc='end')
for j,n in enumerate(('One translation','Five-translation mean','Tidal prediction')):
 x=64+300*j;line(x,493,x+28,493,[c1,c2,c3][j],3);label(x+38,498,n,15)
curve(X(t0),Y(y[0]),c1,2)
curve(X(t0),Y(y.mean(axis=0)),c2,5)
curve(X(t0),Y(pred),c3,2,'5 4')
label(540,745,'Time',15,anc='middle')
out.append('</svg>')
Path('shape.svg').write_text(''.join(out))
