from plot import *
R=json.loads(Path('results.json').read_text())
text(58,60,'R284    /    FOUR-WAVE RESPONSE AT EXACT RESONANCE',teal,23,700)
text(58,124,'How long does a missing second harmonic matter?',ink,47,700)
text(58,180,'The fourth-order contribution from unprepared waves starts small. Relative to the prepared',mid,27)
text(58,219,'contribution it approaches the same long-time rate. The time scale grows roughly as n cubed.',mid,27)
text(402,300,'Response versus elapsed periods',ink,30,700,'middle')
text(1142,300,'Response versus accumulated phase',ink,30,700,'middle')
for a0 in (402,1142):text(a0,340,'In-phase ratio to the prepared coefficient',mid,23,400,'middle')
Y=lambda v:780-306*v
for L in (139,877):
    for z in (0,.25,.5,.75,1,1.25):
        line(L-3,Y(z),L+555,Y(z),ink if z==1 else grid,2)
        text(L-18,Y(z)+7,f'{z:g}',mid,22,400,'end')
X=lambda p:139+137*math.log10(p/1e4)
for i,label in enumerate(('10⁴','10⁵','10⁶','10⁷','10⁸')):
    text(139+137*i,825,label,mid,22,400,'middle')
xx=lambda t:877+46*t
for u in range(0,13,2):text(xx(u),825,u,mid,22,400,'middle')
curve([(xx(i/100),Y(1-(math.sin(i/100)/(i/100) if i else 1.))) for i in range(1201)],ink,4)
for n,col,shift in ((32,teal,0),(48,blue,.25),(62,warm,.50)):
    r=next(q for q in R['curves'] if q['n']==n)
    pts=[(X(t),Y(v)) for t,v in zip(r['periods'],r['ratio']) if 1e4<=t<=1e8]
    curve(pts,col,3)
    u=[(xx(abs(t*r['beat'])),Y(v)) for t,v in zip(r['periods'],r['ratio']) if .12<=abs(t*r['beat'])<=12.]
    for pt in u[int(shift*80)::64]:dot(*pt,col,6)
text(411,867,'Periods, logarithmic scale',mid,24,400,'middle')
text(1150,867,'Periods × absolute beat frequency',mid,24,400,'middle')
key(111,925,teal,'n = 32');key(311,925,blue,'n = 48');key(512,925,warm,'n = 62')
key(934,925,ink,'1 − sin(x) / x')
line(56,979,1475,979)
text(58,1025,'The envelope error is below 0.00003853 for every positive integer period count.',ink,28,700)
text(58,1069,'Both panels show calculated Taylor coefficients. The bound does not imply indefinite growth of a finite field.',mid,24)
save('asymptotic')
