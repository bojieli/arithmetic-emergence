from plot import *
rows=json.loads(Path('results.json').read_text())
text(66,66,'Two different input pairs drive the same wave',ink,44,700)
text(66,120,'The output at twice the long wave’s spatial frequency starts empty. We track its complex amplitude.',mid,25)
key(74,194,teal,'Moving mean');key(494,194,warm,'Fixed background')
dot(1090,190,ink);text(1110,199,'Direct measurement',ink,23,700)
for j,title in enumerate(['Long wave squared','Product of the two short waves']):
    r=next(x for x in rows if x['n']==32 and x['i']==0 and x['a']==2 and x['k']==2+j)
    x0=396+740*j;y0=586
    # Rotate both axes by the same normalized calculated single-period phase within each panel.
    unit=complex(*r['fixed'][1]);unit=unit/abs(unit)
    norm=r['peak']*unit
    u={k:[complex(*v)/norm for v in r[k]] for k in ('pred','obs','fixed')}
    text(x0,268,title,ink,27,700,'middle')
    text(x0,309,'Predicted peak %.3g'%r['peak'],mid,23,400,'middle')
    X=lambda x:x0-115+x*415
    Y=lambda y:y0-190-y*410
    for pos in (0,.25,.5):
        line(X(pos),Y(.05),X(pos),Y(-1.08))
        text(X(pos),Y(.085),f'{pos:g}',mid,20,400,'middle')
    for pos in (0,-.25,-.5,-.75,-1):
        line(X(-.35),Y(pos),X(.65),Y(pos));text(X(-.4),Y(pos)+6,f'{pos:g}',mid,20,400,'end')
    for k,col in [('fixed',warm),('pred',teal)]:curve([(X(v.real),Y(v.imag)) for v in u[k]],col,4)
    for i,v in enumerate(u['obs']):
        if i%2 and abs(v)>.02:dot(X(v.real),Y(v.imag),ink,5)
line(65,891,1475,891)
text(65,939,'Horizontal and vertical axes show real and imaginary parts in a frame rotating at the output’s free frequency.',mid,23)
text(65,984,'Each panel uses its own predicted peak and initial phase as units. Dots come from the four-phase separation.',mid,23)
text(65,1040,'R311   /   resolution 32   /   doubled inputs   /   same generated spatial frequency in both panels',teal,23,700)
save('pairs')
