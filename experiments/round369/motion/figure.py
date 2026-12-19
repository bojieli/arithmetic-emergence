from plot import *
d=json.loads(Path('results.json').read_text())
series=json.loads(Path('series.json').read_text())
text(72,81,'The moving packet stays concentrated, but its rate shifts',ink,45,700)
text(72,140,'The same initial phase gradient launches two R = 20 packets. Only one experiences nonlinear interactions.',mid,26)
key(77,213,teal,'Interacting field')
key(397,213,warm,'Free field')
key(699,213,mid,'Rate predicted from measured speed')
def chart(x,y,w,h,title,xmax,ymin,ymax,ys):
    text(x,y-38,title,ink,26,700)
    X=lambda v:x+v*w/xmax;Y=lambda v:y+h-(v-ymin)/(ymax-ymin)*h
    for v in ys:line(x,Y(v),x+w,Y(v));text(x-11,Y(v)+7,f'{v:.3g}',mid,19,400,'end')
    for v in ((0,60,120,180,240) if xmax==246 else (0,.05,.1,.15)):
        text(X(v),y+h+31,f'{v:g}',mid,19,400,'middle')
    return X,Y
for j,(field,label,ys) in enumerate([('W','Center displacement along W',[0,30,60,90]),('core','Fraction of initial action inside 2R',[0,.25,.5,.75,1])]):
 x,y=chart(116+725*j,320,582,215,label,246,0,ys[-1],ys)
 for group,col in [('base',teal),('free',warm)]:
    u=series[group+'_20_15']
    curve([(x(t),y(z)) for t,z in zip(u['t'],u[field])],col)
 text(410+j*725,607,'Elapsed model time at gradient 0.15',mid,22,400,'middle')
for j,(group,col,title) in enumerate([('base',teal,'Interacting packet, rate relative to rest'),('free',warm,'Free packet, rate relative to rest')]):
 x,y=chart(116+725*j,713,582,205,title,.15,.92,1,[.92,.94,.96,.98,1])
 r=sorted([z for z in d.values() if z['group']==group and z['R']==20 and z['k']>=0],key=lambda z:z['k'])
 for name,c in [('expected',mid),('phase_ratio',col)]:
    pts=[(x(z['k']),y(z['late'][name])) for z in r];curve(pts,c,4,'8 5' if c==mid else '')
    for u,v in pts:dot(u,v,c,6)
 text(410+j*725,987,'Initial phase gradient per site',mid,22,400,'middle')
text(72,1051,'The speed estimate uses the square root of 1 − v². Both rates and speeds use the second half of the record.',mid,24)
save('motion')
