from plot import *
R=json.loads(Path('results.json').read_text())['rows']
text(58,61,'R278    /    LOCALIZED PACKETS IN AN EVOLVING FIELD',teal,23,700)
text(58,125,'A reading at the center cannot predict the whole collision',ink,46,700)
text(58,182,'Two reflected backgrounds have identical isolated energy and central histories. The same pair',mid,27)
text(58,221,'of moving packets encounters different spatial profiles. Its response distinguishes the backgrounds.',mid,27)
text(405,300,'Background alone at the center',ink,30,700,'middle')
text(405,342,'Scalar field value',mid,23,400,'middle')
text(1152,300,'Interaction of the two packets',ink,30,700,'middle')
text(1152,342,'Response relative to the vacuum peak',mid,23,400,'middle')
for panel in [0,1]:
 x=lambda p:145+panel*740+4.21*p
 y=(lambda z:687-1730*z) if panel==0 else (lambda z:775-414*z)
 for v in ([-.05,0,.05,.10,.15] if not panel else [0,.2,.4,.6,.8]):
    line(x(0)-6,y(v),x(128)+12,y(v))
    text(x(0)-22,y(v)+7,f'{v:g}',mid,22,400,'end')
 for p in (0,32,64,96,128):text(x(p),825,p,mid,22,400,'middle')
 text(x(64),871,'Drive periods',mid,24,400,'middle')
 for i,col in ((84,teal),(87,warm)):
    r=R[i];d=r['corrected']
    if panel==0:
        pts=[(x(16*j),y(v)) for j,v in enumerate(r['central'])]
        curve(pts,col,6 if i==84 else 3,'' if i==84 else '8 8')
        for xy in pts:dot(*xy,col,10 if i==84 else 5)
    else:
        pts=lambda k:[(x(16*j),y(v/d['reference'])) for j,v in enumerate([0]+d[k])]
        curve(pts('forecast'),col)
        for xy in pts('measured'):dot(*xy,col,7)
key(87,927,teal,'Positive shift');key(390,927,warm,'Negative shift')
text(849,937,'Curves are predictions. Dots are measurements.',mid,23)
line(56,981,1475,981)
text(58,1028,'At period 128 the two responses differ by 19.45% of the vacuum reference.',ink,28,700)
text(58,1071,'This small signed energy signal differs by about one ten-billionth of total initial energy. Shown for test series 7.',mid,23)
save('background')
