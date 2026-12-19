import numpy as np
from pathlib import Path
def norm(z):return np.sqrt(np.mean(abs(z)**2))
dest=[]
def line(x,y,u,v,color='#dbe2e9',w=1):dest.append(f'<path stroke="{color}" stroke-width="{w}" d="M{x} {y}L{u} {v}"/>')
def label(x,y,s,c='#183448',size=16,anc='start',bold=400):dest.append(f'<text x="{x}" y="{y}" font-family="Arial,sans-serif" font-weight="{bold}" font-size="{size}" text-anchor="{anc}" fill="{c}">{s}</text>')
dest.append('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 820"><rect width="1080" height="820" fill="white"/>')
label(54,50,'Tidal deformation of the central clock',size=30,bold=700)
label(54,82,'Real and imaginary parts of W₂ / W₀ at radius 40',size=19)
colors=['#137785','#d56822','#483984']
for ix,name in enumerate(('Full evolution','Linear quadrupole','Nonlinear angular model')):
 x=60+310*ix;line(x,116,x+30,116,colors[ix],4);label(x+39,121,name)
for i,(D,A,path) in enumerate([(220,1.45259,'data'),(260,1.45259,'data'),(300,1.45259,'held/data'),(220,1.67454,'held/data')]):
 code='ABA' if A<1.5 else 'CBC'
 name=Path(f'{path}/w_{D}_0_reverse_2_0.05_1100.npz')
 if not name.exists():continue
 a=np.load(name)
 y=a['l2_64']/a['l0_64']
 gal=np.load(f'../../round511/tide/gal_{A:.5f}_{D}_2_0.05_4_False.npz')['z'][:,1:].reshape(1101,3,4)
 g=gal[:,:,1]/gal[:,:,0]
 tag=str(D) if A<1.5 else 'C_220'
 q=np.load(f'../../round511/tide/pred_{tag}_2_0.05_2.npz')['ratio']
 print(code,D,'RMS discrepancy vs model denominator',*[norm(z[400:]-y[400:])/norm(z[400:]) for z in (q,g)])
 print(code,D,'relative errors vs measured l2, l4, l6')
 for k in (1,2,3):
    b=a[f'l{k*2}_64'][400:]/a['l0_64'][400:]
    print(2*k,norm(b-gal[400:,:,k]/gal[400:,:,0])/norm(b))
 x0=100+(i%2)*505; y0=292+310*(i//2)
 label(x0,y0-128,f'{code}   D = {D}'+('    held out' if i>=2 else ''),size=18,bold=600)
 for tm in [400,600,800,1000,1100]:
    x=x0+(tm-400)*.575;line(x,y0-110,x,y0+110);label(x,y0+132,str(tm),size=14,anc='middle')
 for val in [-.04,0,.04,.08]:
    yy=y0+25-1350*val
    line(x0,yy,x0+402.5,yy,'#96a6b5' if val==0 else '#dbe2e9');label(x0-9,yy+5,f'{val:.2f}',size=14,anc='end')
 for j,z in enumerate([y,q,g]):
    for v in (z.real,z.imag):
        pts=' '.join(f'{x0+u*.575:.1f},{y0+25-1350*v[u+400,1]:.2f}' for u in range(0,701,2))
        dash='stroke-dasharray="4 4"' if j==2 else ''
        dest.append(f'<polyline fill="none" stroke="{colors[j]}" stroke-width="{[4,1.8,1.8][j]}" {dash} points="{pts}"/>')
label(540,777,'Time in simulation units',anc='middle')
label(540,804,'Both outer clocks reverse their internal rotation. The darker dashed line shows the nonlinear prediction.',size=14,anc='middle')
dest.append('</svg>')
Path('deformation.svg').write_text(''.join(dest))
