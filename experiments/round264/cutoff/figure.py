from plot import *
rows=json.loads(Path('results.json').read_text())['rows']
text(58,61,'R264    /    ONE LONG WAVE AND TWO SHORT WAVES',teal,23,700)
text(58,126,'Refinement closes one channel of energy transfer',ink,49,700)
text(58,183,'At fixed physical wave number 1, the three phases can sum to one full turn through refinement 31.',mid,27)
text(58,222,'From 32 onward even the fastest possible pair falls short. The transfer is already very weak by then.',mid,27)
text(405,298,'Upper bound on phase excess',ink,30,700,'middle')
text(405,342,'Radians per period near the threshold',mid,23,400,'middle')
text(1152,298,'Peak response of the long wave',ink,30,700,'middle')
text(1152,342,'Fraction of starting wave energy',mid,23,400,'middle')
x=lambda n:155+(n-26)*48
y=lambda v:592-v*34000
for v in [-.004,-.002,0,.002,.004,.006]:
    line(152,y(v),692,y(v),grid if v else ink)
    text(139,y(v)+8,f'{v:g}',mid,22,400,'end')
for n in range(26,38):
    if n%2==0:text(x(n),824,n,mid,22,400,'middle')
def theta(l):
    f=.2*math.log(84.79318771573914)-.8
    u,v=2+.04*(f-l),2+.04*(-f/(1+.04*f)-l)
    return math.acos(1+.5*((u*v)**2-(u+v)**2))
K=.20890894205034952
for n in range(26,38):
    c=teal if n<32 else warm
    v=theta((1+K)/n**2)+2*theta(12*(1+K))-2*math.pi
    line(x(n),y(0),x(n),y(v),c,8);dot(x(n),y(v),c,9)
text(405,873,'Refinement n',mid,23,400,'middle')
key(107,929,teal,'Match possible');key(406,929,warm,'Excluded')
X=lambda n:918+math.log2(n)*88
Y=lambda v:387-35*(5+math.log10(v))
for j,label in enumerate(('10⁻⁵','10⁻⁷','10⁻⁹','10⁻¹¹','10⁻¹³','10⁻¹⁵','10⁻¹⁷')):
    if j==6:break
    line(910,387+70*j,1467,387+70*j)
    text(891,395+70*j,label,mid,22,400,'end')
for n in (1,2,4,8,16,32,64):text(X(n),830,n,mid,23,400,'middle')
line(910,Y(1e-10),1467,Y(1e-10),warm,3,'9 6')
curve([(X(r['n']),Y(r['smooth']['forecast'])) for r in rows[:12]],blue,3)
for r in rows[:12]:
    if r['smooth']['pass']:dot(X(r['n']),Y(r['smooth']['peak']),teal,9)
text(1165,873,'Refinement n',mid,23,400,'middle')
key(819,929,teal,'Observed');key(1051,929,blue,'Predicted');key(1280,929,warm,'Threshold')
line(56,981,1475,981)
text(58,1027,'The phase bound applies to one three-wave interaction. Other interactions remain possible.',ink,26,700)
text(58,1070,'Right panel shows 2,048 periods. Predictions below the resolution threshold are shown without measurement dots.',mid,23)
save('cutoff')
