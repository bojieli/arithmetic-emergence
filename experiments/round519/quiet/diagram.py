from pathlib import Path
from measure import *
parts=['<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="805" viewBox="0 0 1080 805"><rect width="1080" height="805" fill="#faf9f4"/><g font-family="sans-serif" fill="#142f47" font-size="14">']
def text(x,y,t,size=14,anchor='start',color='#142f47'):
 parts.append(f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" text-anchor="{anchor}">{t}</text>')
def rect(x,y,w,h,color,stroke='none',thick=1):
 parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{color}" stroke="{stroke}" stroke-width="{thick}"/>')
def line(x,y,X,Y,color='#CCD2D4',width=1):
 parts.append(f'<path d="M{x},{y}L{X},{Y}" fill="none" stroke="{color}" stroke-width="{width}"/>')
text(44,39,'Can the radial calculation predict a returning clock?',26)
text(44,66,'Nominal speed 0.016. Each shaded band is a 100-unit impulse. Lag errors use the measured energy center.')
for col,w in enumerate([.394591845,.407]):
 u=87+516*col
 f=np.load(f'g_700d100_{w}_1_0.05_1040_0.016_1620_0.npz')
 z=np.load(f'chosen_{w}_100_0.016_1_0.05_1040_1620.npz')
 r=np.load(f'rest_{w}_0_0_1_0.05_1040_1620.npz')
 t=z['t'];x=z['e150'];X,Y=f['W'].T;U,V=f['R'].T
 phase=lambda a:np.unwrap(np.angle(a))
 derivative=lambda x:savgol_filter(x,41,3,deriv=1,delta=.5)
 u2=derivative(f['x']);v=derivative(x)
 p=cumulative_trapezoid(u2**2/2,t,initial=0)*np.gradient(phase(X),t)
 m=p+((Y+f['x']*U+.5*f['x']**2*V)/X).imag
 proper=cumulative_trapezoid(np.sqrt(1-v**2),t,initial=0)
 lag=phase(r['Worigin'])-CubicSpline(t,phase(r['Worigin']))(proper)
 measured=phase(z['We150'])-phase(r['Worigin'])+lag
 text(u+210,109,['A   ·   ω = .394592','B   ·   ω = .407'][col],18,'middle')
 for j,(arr,ticks,label) in enumerate([([x,f['x']],[0,4,8,12],'Axial position'),([100*measured/lag[-1],100*m/p[-1]],[-12,-6,0,6,12],'Moving phase error · % of final lag'),([1e3*(measured-m)],[-2,-1,0,1,2],'Measured minus forecast · mrad')]):
    top=147+190*j;height=148
    Ypos=lambda val:top+height*(ticks[-1]-val)/(ticks[-1]-ticks[0])
    text(u,top-9,label)
    for s in [0,700,1400]:rect(u+s*420/1620,top,100*420/1620,height,'#e9e6db')
    for tick in ticks:
        line(u,Ypos(tick),u+420,Ypos(tick),'#6f8191' if tick==0 else '#d4d6d6')
        text(u-8,Ypos(tick)+5,str(tick),13,'end')
    for l,a in enumerate(arr):
        print(w,j,l,a.min(),a.max())
        pts=' '.join(f'{u+t[i]*420/1620:.1f},{Ypos(a[i]):.2f}' for i in range(0,len(t),3))
        dash='stroke-dasharray="6 3"' if l else ''
        color=['#126b73','#b85522'][l] if j<2 else '#573776'
        parts.append(f'<polyline points="{pts}" stroke="{color}" stroke-width="{1.6 if l or j==2 else 2.4}" fill="none" {dash}/>')
 for i in range(7):text(u+i*70,699,str(i*270),13,'middle')
 text(u+210,725,'Time',14,'middle')
for i,(x,label,color) in enumerate([(55,'Axial evolution','#126b73'),(275,'Quadratic radial forecast','#b85522'),(615,'Difference in phase error','#573776')]):
 line(x,766,x+30,766,color,3);text(x+39,771,label)
open('prospective.svg','w').write(''.join(parts+['</g></svg>']))
