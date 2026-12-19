from verify import *
p=['<svg xmlns="http://www.w3.org/2000/svg" width="1210" height="630" viewBox="0 0 1210 630"><rect width="1210" height="630" fill="#fcfbf5"/>']
def text(x,y,s,size=18,weight=400,anchor='start'):
 p.append(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}" fill="#163541" font-family="Arial,Helvetica,sans-serif">{s}</text>')
def line(x,y,a,b,col='#cbd6cd',width=1):
 p.append(f'<line x1="{x}" y1="{y}" x2="{a}" y2="{b}" stroke="{col}" stroke-width="{width}"/>')
def path(v,col):
 p.append('<polyline fill="none" stroke="'+col+'" stroke-width="3" points="'+' '.join(f'{x:.3f},{y:.3f}' for x,y in v)+'"/>')
text(33,52,'A clock can travel while its wave packet spreads',36,700)
text(33,91,'The simulation subtracts the alternating background. Each curve tracks the first internal harmonic.',20)
colors=['#007967','#2864a0','#ad501d']
for j,s in enumerate(['Moving, width 9.5','Moving, width 12.5','At rest, width 12.5']):
 line(37+366*j,133,81+366*j,133,colors[j],4);text(92+366*j,140,s,19,600)
for j,label in enumerate(['Accumulated phase in turns','Counter energy inside the moving cylinder']):
 x0=88+588*j;top=[8,100][j];text(x0-35,192,label,21,600)
 for k in range(5):
  y=484-k*66
  line(x0,y,x0+460,y)
  text(x0-9,y+5,str(k*top//4)+('%' if j else ''),16,400,'end')
  text(x0+115*k,511,k*24,16,400,'middle')
 text(x0+230,545,'Elapsed model time',18,500,'middle')
 for n,i in enumerate([19,21,23]):
  a=[list(map(float,t.split())) for t in Path(f'extended{i}.txt').read_text().splitlines()]
  z=[complex(x[4],x[5]) for x in a]
  values=list(accumulate([-cmath.phase(b*x.conjugate())/tau for x,b in zip(z,z[1:])],initial=0)) if not j else [100*t[18]/t[16] for t in a]
  path([(x0+460*t[1]/480,484-264*v/top) for t,v in zip(a,values)],colors[n])
text(33,596,'The cylinder follows the measured perturbation center. Its radius and half-length are both fixed at 16 model units.',18)
Path('packet.svg').write_text('\n'.join(p+['</svg>'])+'\n')
