from plot import *
R=json.loads(Path('results.json').read_text())['comparisons'][0]
text(58,60,'R282    /    AN EXACT SYMMETRY TEST',teal,23,700)
text(58,123,'What can a detector at the center miss?',ink,51,700)
text(58,180,'The two isolated fields agree on all four dashed lines at every time. Their values, gradients and',mid,27)
text(58,219,'second and third spatial derivatives at the center agree too. Finite packets sample the regions between.',mid,27)
text(406,296,'Initial background fields',ink,31,700,'middle')
text(1126,296,'Difference in packet response',ink,31,700,'middle')
text(1126,338,'Percentage of the vacuum reference',mid,24,400,'middle')
def color(z):
    f=min(abs(z)/.275,1.)
    target=(180,69,22) if z>0 else (14,84,130)
    return '#'+''.join(f'{round(a0+f*(b-a0)):02x}' for a0,b in zip((250,250,241),target))
for x0,sign in ((55,1),(435,-1)):
    text(x0+167,353,'A' if sign>0 else 'B',ink,27,700,'middle')
    n=84
    for i in range(n):
        for j in range(n):
            x=(i-41.5)*.082;w=(41.5-j)*.082
            z=.2*math.exp(-.5*(x*x+w*w))*(1+2*sign*x*w*(x*x-w*w))
            a.append(f'<rect x="{x0+i*4}" y="{380+j*4}" width="4.1" height="4.1" fill="{color(z)}"/>')
    for dx,dy in ((1,0),(0,1),(1,1),(1,-1)):
        line(x0+168-167*dx,548-167*dy,x0+168+167*dx,548+167*dy,ink,1.65,'5 7')
    dot(x0+168,548,ink,6)
for i in range(240):
    z=(i/239-.5)*.55
    line(172+2*i,780,172+2*i,798,color(z),3)
text(150,798,'−.275',mid,21,400,'end');text(675,798,'+.275',mid,21)
text(412,833,'0',mid,21,400,'middle')
text(412,880,'Same scale for both fields',mid,24,400,'middle')
X=lambda p:889+p*4.35
Y=lambda v:585-v*47
for t in (0,32,64,96,128):text(X(t),835,t,mid,22,400,'middle')
for v in [-4,-2,0,2,4]:
    line(884,Y(v),1450,Y(v))
    text(865,Y(v)+8,f'{v:g}%',mid,21,400,'end')
for k,c,m in [('contrast',teal,1),('swap',warm,-1),('equal',blue,0)]:
    pts=lambda z,scale:[(X(16*i),Y(100*x/scale)) for i,x in enumerate([0]+z)]
    curve(pts([m*v for v in R['expected']],R['ref']),c,4)
    for xy in pts(R[k],R['refnull' if k=='equal' else 'ref'])[1:]:dot(*xy,c,7)
text(1160,878,'Drive periods',mid,24,400,'middle')
text(60,935,'Packet widths along the two axes, in lattice sites',ink,23,700)
key(821,928,teal,'48 × 132');key(1040,928,warm,'132 × 48');key(1261,928,blue,'84 × 84')
line(56,977,1475,977)
text(58,1022,'Interchanging the packet widths reverses the difference. Equal widths cancel it.',ink,28,700)
text(58,1068,'Curves show predictions. Dots show measured changes in the signed interaction signal, field A minus field B.',mid,23)
save('symmetry')
