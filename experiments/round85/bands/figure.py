import math,json,subprocess
from pathlib import Path
d=json.loads(Path('results.json').read_text())
groups=d['data'][:36];cal=groups[0];primary=d['primary']['T']
ink='#142f48';grey='#496480';teal='#00776a';rust='#b13b18';paper='#fcfbf7';blue='#34589b';green='#bcdfd1';grid='#cfdbdf'
s=[f'<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="830"><rect width="100%" height="100%" fill="{paper}"/>']
def label(x,y,z,n=18,c=ink,weight=400,align='start'):
 s.append(f'<text x="{x}" y="{y}" font-family="Arial, sans-serif" font-size="{n}" font-weight="{weight}" text-anchor="{align}" fill="{c}">{z}</text>')
def line(pts,c,w=3,dash=''):
 v=' '.join(str(x)+','+str(y) for x,y in pts)
 s.append(f'<polyline points="{v}" stroke="{c}" stroke-width="{w}" fill="none" stroke-dasharray="{dash or "none"}"/>')
def dots(pts,c,r=4):
 for x,y in pts:s.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>')
def chart(x,y,title,lo,hi,ticks,xt,xmax,labels=None):
 label(x-20,y-48,title,21,ink,700)
 tx=lambda v:x+v*475/xmax
 ty=lambda v:y+174*(1-(v-lo)/(hi-lo))
 for i in ticks:
  line([(x,ty(i)),(x+475,ty(i))],grid,1)
  label(x-12,ty(i)+6,i,15,grey,400,'end')
 for i,txt in zip(xt,labels or xt):label(tx(i),y+198,txt,16,grey,400,'middle')
 return lambda vals:[(tx(i),ty(z)) for i,z in vals]
label(53,53,'Two packets at the same speed bend by different amounts',34,ink,700)
label(55,88,'One externally driven lattice    /    Matched speed 0.68    /    Same harmonic and launch width    /    Two carrier wavelengths',19,grey)
tm=[0,16,32,48,64]
for x,key,title,ylim,ticks,factor in [(95,'vacuum_w','1    Forward distance without a source',45,[0,10,20,30,40],1),(715,'outward','2    Outward displacement  × 1,000,000',40,[0,10,20,30,40],1e6)]:
 pt=chart(x,182,title,0,ylim,ticks,tm,64)
 for i,color in [(0,teal),(1,rust)]:
  vals=pt([(j*1.6,t*factor) for j,t in enumerate(groups[i][key])])
  if not i:line(vals,color,3)
  else:dots(vals[::3]+vals[-1:],color)
 label(x,163,'Long wave',17,teal,700);label(x+145,163,'Short wave',17,rust,700);label(x+465,163,'time →',16,grey,400,'end')
pt=chart(95,501,'3    Bend per field template  × 100,000',0,18,[0,4,8,12,16],[0,1,2,3],3.6)
label(95,482,'Common metric',16,rust,700);label(246,482,'Curvature model',16,teal,700);label(559,482,'Dₓ² →',17,grey,400,'end')
base=cal['B']/cal['T']*1e5
line(pt([(0,base),(3.6,base)]),rust,2,'8 6')
line(pt([(0,0),(3.6,base*3.6/cal['Dx']**2)]),teal,2.8)
dots(pt([(r['Dx']**2,r['B']/r['T']*1e5) for r in groups]),ink,4)
label(695,453,'4    Held-out predictions within 20% of the bend',21,ink,700)
for i,(k,name,color) in enumerate([('metric','Calibrated metric',rust),('dispersion','Calibrated dispersion',teal),('absolute','Dispersion without calibration',blue)]):
 z=primary[k];y=492+i*79
 label(715,y,name,17,ink,600)
 label(1185,y,f"{z['passes']} of {z['n']}",18,color,700,'end')
 line([(715,y+20),(1185,y+20)],grid,14)
 line([(715,y+20),(715+470*z['passes']/z['n'],y+20)],color,14)
label(55,754,'Dark dots show all primary trials. The static metric predicts one value after averaging the field over each packet.',20,ink,700)
label(55,790,'The alternative uses packet dispersion. Both calibrations use one bend. These tests address a specific lattice and static metric.',18,grey)
s.append('</svg>')
Path('bands.svg').write_text('\n'.join(s))
subprocess.run(['rsvg-convert','bands.svg','-o','bands.png'],check=True)
