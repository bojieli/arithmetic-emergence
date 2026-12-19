from plot import *
allrows=json.loads(Path('results.json').read_text())
z={(x['n'],x['j']):x for x in allrows if x['i']==0}
text(63,66,'Which input phase cancels the generated wave?',ink,45,700)
text(63,122,'Two pairs drive the same output frequency. We choose their relative phase to cancel the output at one time.',mid,25)
text(67,205,'Signed complex output',ink,30,700)
text(790,205,'Amplitude remaining at the target time',ink,30,700)
text(67,251,'One matched group at resolution 32',mid,23)
text(790,251,'All nine matched groups',mid,23)
X=lambda x:140+502*x
Y=lambda y:667-y*490
for v in [0,.25,.5,.75,1]:
    line(X(v),Y(-.16),X(v),Y(.65));text(X(v),788,f'{v:g}',mid,22,400,'middle')
for v in [-.1,0,.25,.5]:
    line(X(-.06),Y(v),X(1.07),Y(v));text(93,Y(v)+7,f'{v:g}',mid,22,400,'end')
for j,name,c,px,py in [(4,'Cancel',teal,165,697),(5,'Add',blue,576,641),(6,'Quarter turn',violet,418,398),(7,'Fixed background',warm,175,577)]:
    r=z[32,j]
    u,v=r['pred'];x,y=r['obs']
    a.append(f'<circle cx="{X(u)}" cy="{Y(v)}" r="13" stroke="{c}" stroke-width="3" fill="none"/>')
    dot(X(x),Y(y),c,7);text(px,py,name,c,21,700)
text(396,843,'Real component',ink,23,700,'middle')
text(78,315,'Imaginary component',ink,22,700)
text(75,905,'Circles are forecasts. Dots are measurements.',mid,22)
X=lambda j:905+65*j
Y=lambda x:768-72*(math.log10(max(x,1e-7))+7)
for v,txt in [(1,'1'),(.01,'0.01'),(1e-4,'10⁻⁴'),(1e-6,'10⁻⁶')]:
    line(872,Y(v),1472,Y(v));text(847,Y(v)+7,txt,mid,22,400,'end')
line(872,Y(.001),1472,Y(.001),ink,2,'7 5')
text(1458,Y(.001)-12,'Target limit',ink,21,700,'end')
for p,n in enumerate((32,48,60)):
    for j in range(3):
        r=z[n,j*4];x=X(p*3+j)
        dot(x,Y(r['prior_null']),warm,8)
        dot(x,Y(r['obsabs']),teal,8)
    text(X(3*p+1),832,'n = '+str(n),ink,23,700,'middle')
key(805,897,teal,'Optimized');key(1085,897,warm,'Fixed background')
line(65,952,1475,952)
text(65,996,'All outputs are divided by the predicted constructive result. Input energies match within each group.',mid,24)
text(65,1044,'R315   /   generated second harmonic   /   one selected endpoint per resolution   /   original dynamics',teal,22,700)
save('cancel')
