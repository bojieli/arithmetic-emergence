from run import *
r=json.loads(Path('results.json').read_text())
b=json.loads(Path('bloch.json').read_text())
z=['<svg xmlns="http://www.w3.org/2000/svg" width="1220" height="640" viewBox="0 0 1220 640"><rect width="1220" height="640" fill="#fcfbf5"/>']
def text(x,y,s,size=18,w=400,c='#173441',anchor='start'):
 z.append(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{w}" font-family="Arial,Helvetica,sans-serif" fill="{c}" text-anchor="{anchor}">{s}</text>')
def line(x,y,u,v,c='#c7d0ca',t=1):
 z.append(f'<line x1="{x}" y1="{y}" x2="{u}" y2="{v}" stroke="{c}" stroke-width="{t}"/>')
def path(points,c):
 z.append('<polyline points="'+' '.join(f'{x},{y}' for x,y in points)+'" stroke-width="3" fill="none" stroke="'+c+'"/>')
 for x,y in points:z.append(f'<circle cx="{x}" cy="{y}" r="4" fill="{c}"/>')
teal='#006d63';red='#b84d21';blue='#3754a1'
text(38,53,'Static forcing can shift phase or amplify a wave',35,700)
text(38,91,'Weak waves on a tuned alternating background. The two tests use different input wavelengths.',21)
text(38,145,'Ordinary probes',23,700)
text(38,177,'Largest rate response per unit potential, log scale',18)
text(645,145,'Resonant pair',23,700)
text(645,177,'Amplitude of the original mode',18)
x0=109
for j in range(4):
 y=215+83*j
 text(92,y+5,'1e−'+str(j+4),16,anchor='end')
 line(x0,y,545,y)
peaks=[max(abs(q['odd_rate'][j]) for a in r for q in a['records'] if q['phi']==.1) for j in range(4)]
path([(x0+145*j,215+83*(-4-log10(v))) for j,v in enumerate(peaks)],teal)
for j,t in enumerate(endpoints):text(x0+145*j,498,t,17,anchor='middle')
text(316,527,'Observation length in ticks',18,anchor='middle')
for j in range(4):
 y=464-j*83
 line(696,y,1160,y)
 text(682,y+5,j,17,anchor='end')
for j,t in enumerate([0,8192,16384,24576,32768]):text(696+116*j,498,t,17,anchor='middle')
for phi,delta,col in [(.05,0,red),(-.05,0,blue),(.05,.001,teal)]:
 a=next(q for q in b if q['phi']==phi and q['delta']==delta)
 path([(696+464*x/32768,464-83*y) for x,y,w in a['readings']],col)
text(920,527,'Observation length in four-tick blocks',18,anchor='middle')
for j,(label,c) in enumerate([('Positive drive',red),('Negative drive',blue),('Off resonance',teal)]):
 text(648+181*j,565,label,18,600,c)
text(38,565,'Potential amplitude 0.10, eight probe and box choices.',18)
text(38,608,'Left shows the part of the mean angular rate that reverses with the drive. Right uses a potential amplitude of 0.05.',18)
Path('clock.svg').write_text('\n'.join(z+['</svg>'])+'\n')
