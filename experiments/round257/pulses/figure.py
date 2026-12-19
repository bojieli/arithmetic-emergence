from plot import *
rows=json.loads(Path('results.json').read_text())
text(58,60,'R257    /    LOCALIZED WAVES',teal,23,700)
text(58,124,'Which waves obey the approximate energy balance?',ink,46,700)
text(58,181,'The same energy correction removes most of the response of long waves and leaves the',mid,28)
text(58,221,'short-wave response near resonance almost unchanged. Both effects were predicted before the runs.',mid,28)
text(402,302,'Packets passing through each other',ink,30,700,'middle')
text(402,344,'Percentage of each predicted free peak',mid,23,400,'middle')
text(1145,302,'Corrected peak divided by free peak',ink,30,700,'middle')
text(1145,344,'Logarithmic scale',mid,23,400,'middle')
x=lambda p:136+4.31*p
y=lambda v:773-3.32*v
for v in [0,25,50,75,100]:
    line(130,y(v),696,y(v));text(114,y(v)+7,f'{v:g}',mid,22,400,'end')
for p in (0,32,64,96,128):text(x(p),824,p,mid,22,400,'middle')
for i,col in ((0,teal),(2,blue),(4,warm)):
    r=rows[i]
    points=lambda k:[(x(0),y(0))]+[(x(16*(j+1)),y(100*q/r['free']['expected'])) for j,q in enumerate(r['corrected'][k])]
    curve(points('predicted'),col,3)
    for xy in points('paired')[1:]:dot(*xy,col,7)
text(407,869,'Drive periods',mid,24,400,'middle')
key(82,925,teal,'Width 36');key(285,925,blue,'Width 72');key(486,925,warm,'Width 120')
Y=lambda u:429-79*math.log10(u)
for j,s in enumerate(('1','0.1','0.01','0.001','0.0001')):
    line(911,429+j*79,1461,429+j*79)
    text(896,436+j*79,s,mid,22,400,'end')
for i,idx in enumerate([0,2,4,20,24,25]):
    v=rows[idx]['ratio'];X=940+95*i;col=teal if i<3 else violet if i==3 else warm
    line(X,785,X,Y(v),col,10);dot(X,Y(v),col,10)
    text(X,827,rows[idx]['s'],mid,22,400,'middle')
    text(X,Y(v)-22,f'{v:.2f}' if v>.1 else '0.023' if v>.01 else '≈ 8e−5',col,20,700,'middle')
text(1180,869,'Packet width in grid sites',mid,24,400,'middle')
key(824,925,teal,'Resonant');key(1030,925,violet,'No drive');key(1210,925,warm,'Long waves')
line(56,981,1475,981)
text(58,1028,'Left panel curves show predictions. Dots show independent nonlinear measurements.',ink,27,700)
text(58,1071,'Six initial sign choices isolate the interaction of both packets. Total energy changes are much smaller than 1%.',mid,23)
save('pulses')
