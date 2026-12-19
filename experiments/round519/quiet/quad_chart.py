from pathlib import Path
exec(Path('diagram.py').read_text().split("text(44,39")[0])
text(44,39,'One round trip, four independently measured clock errors',25)
text(44,67,'Error relative to the predicted lag at reunion, in percent. Shading marks the three pulses.')
colors=['#136b73','#b85522']
for i,w in enumerate([.394591845,.407,.38798,.3894]):
 u=84+513*(i%2);top=141+290*(i//2)
 f=np.load(f'fine/g_525d180_{w}_1_0.05_905_0.016_1350_0.npz')
 z=np.load(f'quad_{w}_180_0.016_1_0.05_905_1350.npz')
 r=np.load(f'rest_{w}_0_0_1_0.05_905_1350.npz')
 t=z['t'];x=z['e150'];X,Y=f['W'].T;U,V=f['R'].T;xp=f['x']
 phase=lambda a:np.unwrap(np.angle(a))
 derivative=lambda x:savgol_filter(x,41,3,deriv=1,delta=.5)
 p=cumulative_trapezoid(derivative(xp)**2/2,t,initial=0)*np.gradient(phase(X),t)
 m=p+((Y+xp*U+.5*xp*xp*V)/X).imag
 proper=cumulative_trapezoid(np.sqrt(1-derivative(x)**2),t,initial=0)
 lag=phase(r['Worigin'])-CubicSpline(t,phase(r['Worigin']))(proper)
 measured=phase(z['We150'])-phase(r['Worigin'])+lag
 Ypos=lambda val:top+105-8.4*val
 text(u,top-22,'ABCD'[i]+'   ·   ω = '+str(w)+('   ·   held out' if i==3 else ''),18)
 for s in [0,525,1050]:rect(u+s*420/1350,top,180*420/1350,210,'#e9e6db')
 for tick in [-10,-5,0,5,10]:
    line(u,Ypos(tick),u+420,Ypos(tick),'#6f8191' if tick==0 else '#d4d6d6')
    text(u-8,Ypos(tick)+5,str(tick),13,'end')
 for l,a in enumerate([100*measured/lag[-1],100*m/p[-1]]):
    print(i,l,min(a),max(a))
    pts=' '.join(f'{u+t[j]*420/1350:.1f},{Ypos(a[j]):.2f}' for j in range(0,len(t),3))
    dash='stroke-dasharray="6 3"' if l else ''
    parts.append(f'<polyline points="{pts}" stroke="{colors[l]}" stroke-width="{1.7 if l else 2.7}" fill="none" {dash}/>')
 for j in range(6):text(u+j*84,top+232,str(j*270),13,'middle')
 if i>=2:text(u+210,top+258,'Time',14,'middle')
for i,(x,label) in enumerate([(66,'Direct axial result'),(340,'Quadratic field prediction')]):
 line(x,733,x+30,733,colors[i],3);text(x+39,738,label)
text(66,770,'Nominal speed 0.016. Pulse duration 180 and spacing 525 were selected using the A, B and C radial forecasts.')
open('four.svg','w').write(''.join(parts+['</g></svg>']))
