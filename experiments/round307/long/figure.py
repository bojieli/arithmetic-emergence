from plot import *
rows=json.loads(Path('results.json').read_text())
r={x['i']:x for x in rows if x['j']==9 and x['k']==3}
text(67,65,'Following the phase beyond a single turn',ink,44,700)
text(67,119,'At triple launch amplitude, the forecast accumulates 37.26 radians of excess phase in magnitude.',mid,26)
key(80,188,teal,'Original');key(380,188,warm,'Reversed mean acceleration')
line(925,186,971,186,ink,4);text(985,194,'Forecast',ink,23,700);dot(1235,186,ink);text(1254,194,'Direct',ink,23,700)
X=lambda u:181+1250*u
text(75,251,'Sine of the summed excess phase',ink,27,700)
Y=lambda v:412-107*v
for v in (-1,0,1):
    line(X(0),Y(v),X(1),Y(v));text(145,Y(v)+7,v,mid,22,400,'end')
for i,c in [(0,teal),(2,warm)]:
    u=r[i];L=u['periods'][-1]
    curve([(X(z/1500),Y(math.sin(u['pred'][-1]*(z/1500)**3))) for z in range(1501)],c,3)
    for t,v in zip(u['periods'],u['obs'][3]):
        if t>L/50:dot(X(t/L),Y(math.sin(v)),c,6)
text(75,600,'Measured angular error in milliradians',ink,27,700)
Y=lambda v:653-v*43
for v in (0,-2,-4):
    line(X(0),Y(v),X(1),Y(v));text(145,Y(v)+7,v,mid,22,400,'end')
for i,c in [(2,warm),(0,teal)]:
    u=r[i]
    for t,v in zip(u['periods'],u['delta']):
        if t>L/50:dot(X(t/L),Y(v*1000),c,6)
for j in range(5):
    x=X(j/4);text(x,907,f'{int(j*L/4):,}',mid,22,400,'middle')
text(790,950,'Elapsed periods',ink,24,700,'middle')
text(75,1012,'Each dot compares a recorded phase with the forecast modulo 2π. The curve is the continuous prediction.',mid,23)
text(75,1051,'R307   /   20,895 sites   /   soft amplitude 3 × 10⁻⁷   /   6,571,452 periods',teal,23,700)
save('long')
