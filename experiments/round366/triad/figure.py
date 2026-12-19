from plot import *
d=json.loads(Path('results.json').read_text())
text(72,77,'The same target frequency can follow two energy balances',ink,43,700)
text(72,136,'Each test uses just three input waves. Changing their frequencies and directions changes the sum of their phase advances.',mid,25)
text(72,218,'Total work divided by the target’s signed action change',ink,30,700)
text(72,264,'Each row uses one target index q. Points show five seed phases at the original coupling.',mid,24)
X=lambda x:415+885*x/math.tau
for theta,title in [(0,'0'),(math.pi,'π'),(math.tau,'2π')]:
    line(X(theta),319,X(theta),817,mid if theta!=math.pi else grid,2,'7 4')
    text(X(theta),308,title,ink,23,700,'middle')
for j,i in enumerate((0,6,1,7,2,3,4,5)):
    y=362+j*60
    z=next(x for x in d['tests'] if x['label']==i and x['name']=='driven')
    col=warm if z['folded'] else teal
    text(72,y+7,f"q = {z['q']}",ink,22,700)
    text(253,y+7,'Folded' if z['folded'] else 'Ordinary',col,22,700)
    line(X(0),y,X(math.tau),y)
    a=[x for x in d['details'][str(i)+'-driven'] if x['keep']]
    for h,u in enumerate(a):dot(X(u['ratio_all']),y+(h-2)*7,col,5)
    if j in (1,3):line(72,y+30,1470,y+30)
    text(1456,y+8,f"{z['primary']:.7f}",col,21,700,'end')
text(72,888,'Ordinary interactions have a signed phase sum near zero. Folded interactions have a sum near one turn.',ink,25,700)
text(72,947,'Ratios include all generated modes. Numbers at right use the seed phase chosen for maximum target gain.',mid,24)
text(72,1003,'The comparison is for a driven lattice. It does not assume a separate energy reservoir for the drive.',mid,24)
save('triad')
