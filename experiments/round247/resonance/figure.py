from plot import *
rows=json.loads(Path('results.json').read_text())['rows']
text(58,60,'R247    /    THREE-WAVE RESONANCE',teal,23,700)
text(58,124,'When can a periodic drive transfer energy to waves?',ink,47,700)
text(58,181,'At a particular combination of wavelengths, each cycle adds a change with the same sign.',mid,28)
text(58,222,'Changing one initial phase reverses that change. Removing the drive nearly eliminates it.',mid,28)
text(402,302,'Change in free wave energy',ink,31,700,'middle')
text(402,344,'Signed response relative to resonant prediction',mid,23,400,'middle')
text(1145,302,'Required cubic correction',ink,31,700,'middle')
text(1145,344,'Coefficient magnitude, logarithmic scale',mid,23,400,'middle')
x=lambda p:140+2.12*p
y=lambda v:594-197*v
for v in [-1,-.5,0,.5,1]:
    line(136,y(v),689,y(v));text(116,y(v)+7,f'{v:g}',mid,23,400,'end')
for p in (0,64,128,192,256):text(x(p),833,p,mid,22,400,'middle')
for i,col in ((1,teal),(9,warm),(15,blue)):
    r=rows[i]
    points=[(x(0),y(0))]+[(x(q['periods']),y(q['signal'])) for q in r['history']]
    curve(points,col)
    for xy in points[3:]:dot(*xy,col,8)
text(407,879,'Drive periods',mid,24,400,'middle')
key(84,932,teal,'Matched');key(281,932,warm,'Reversed');key(485,932,blue,'No drive')
X=lambda n:919+math.log(n/320,4)*86
Y=lambda u:393+66*(4-math.log10(u))
for i,s in enumerate(('10⁴','10³','10²','10','1','0.1','0.01')):
    line(908,393+i*66,1452,393+i*66)
    text(891,401+i*66,s,mid,22,400,'end')
for n,s in [(320,'320'),(5120,'5,120'),(81920,'81,920'),(1310720,'1,310,720')]:
    text(X(n),833,s,mid,22,400,'middle')
for i,col in [(0,teal),(18,warm),(36,blue)]:
    pts=[(X(rows[k+i]['N']),Y(rows[k+i]['required'])) for k in [2,3,4,5,6,1,7]]
    curve(pts,col)
    for t in pts:dot(*t,col,7)
text(1150,879,'Sites along each active axis',mid,24,400,'middle')
key(829,932,teal,'2D, n = 4');key(1045,932,warm,'3D, n = 1');key(1263,932,blue,'3D, n = 4')
line(56,981,1475,981)
text(58,1028,'Near resonance, exact cancellation would require an unbounded cubic coefficient.',ink,28,700)
text(58,1071,'Finite boxes sample nearby wavelengths. The divergence follows from the analytic argument.',mid,24)
save('resonance')
