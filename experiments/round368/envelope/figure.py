import numpy as np
from pathlib import Path
x=np.loadtxt('long.txt')
a=x[x[:,3]==640];b=x[x[:,3]==480]
assert len(a)==len(b)==85 and (a[:,[0,6]]==b[:,[0,6]]).all()
print('max inner change, wall, norm error, budget error',max(abs(a[:,7]-b[:,7])),max(a[:,9]),max(abs(x[:,10])),max(abs(x[:,13])))
out=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 850 500" font-family="Arial,sans-serif"><rect width="850" height="500" rx="15" fill="#f1f6f6"/>']
def txt(x,y,t,s=17,c='#15364b',align='start'):
 out.append(f'<text x="{x}" y="{y}" font-size="{s}" fill="{c}" text-anchor="{align}">{t}</text>')
txt(28,39,'A pulse can expand and then concentrate again',27)
txt(28,69,'Fraction of wave action within twice the initial radius',19)
for i in range(5):
 y=100+68*i
 txt(69,y+6,str(100-25*i)+'%',16,align='end')
 out.append(f'<path d="M80 {y} H656" stroke="#c6d9df"/>')
for i in range(0,17,2):txt(80+36*i,398,i,16,align='middle')
txt(365,425,'Elapsed time in binding units',17,align='middle')
for f,c in zip([0,.25,.5,1,2],['#00695e','#273962','#bb471e','#8153a6','#65737a']):
 v=a[a[:,0]==f]
 xy=' '.join(f'{80+36*t},{372-272*y}' for t,y in v[:,[6,7]])
 out.append(f'<polyline points="{xy}" fill="none" stroke="{c}" stroke-width="3.4"/>')
 for t,y in v[:,[6,7]]:out.append(f'<circle cx="{80+36*t}" cy="{372-272*y}" r="3.5" fill="{c}"/>')
 txt(671,378-272*v[-1,7],f'+{100*f:g}% energy',17,c)
txt(28,458,'Each launch starts with the same Gaussian density and zero field. Labels give the',17)
txt(28,481,'extra kinetic energy in outward motion. This radial model conserves wave action.',17)
Path('retention.svg').write_text(''.join(out)+'</svg>')
