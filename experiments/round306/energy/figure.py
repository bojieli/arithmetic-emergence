from plot import *
z=json.loads(Path('results.json').read_text())
hp=json.loads(Path('corrected.json').read_text())
pair=json.loads(Path('paired.json').read_text())
def select(v):return sorted((x for x in v if x['n']==60 and x['i']==0 and x['k']==2 and x['j']<10),key=lambda r:r['j'])
raw=select(z);correct=select(hp);paired=select(pair)
text(62,67,'Why the smallest phase shifts failed the first test',ink,43,700)
text(62,120,'The free frequency serves as a reference. A small rounding error in it accumulates over 10,681,961 periods.',mid,24)
key(70,193,warm,'Original score');key(463,193,blue,'Matched control');key(940,193,teal,'Higher-precision reference')
X=lambda j:200+1170*(raw[j]['level']-.25)/2.75
Y=lambda v:785-81*(math.log10(max(v,1e-6))+6)
for i,label in [(-1,'10%'),(-2,'1%'),(-3,'0.1%'),(-4,'0.01%'),(-5,'0.001%'),(-6,'0.0001%')]:
    y=Y(10**i);line(172,y,1425,y);text(148,y+7,label,mid,22,400,'end')
line(172,Y(.02),1425,Y(.02),ink,2,'8 6')
text(1410,Y(.02)-12,'2% limit',ink,22,700,'end')
text(75,275,'Worst phase error over the trajectory, as a fraction of predicted endpoint magnitude',ink,25,700)
for data,name,col,dx in [(raw,'err',warm,-8),(paired,'paired',blue,0),(correct,'corrected',teal,8)]:
    pts=[(X(j)+dx,Y(r[name])) for j,r in enumerate(data)]
    curve(pts,col,2)
    for x,y in pts:dot(x,y,col,7)
for j,r in enumerate(raw):
    text(X(j),838,f"{r['level']:g}×",mid,22,500,'middle')
text(790,894,'Input amplitude multiplier',ink,24,700,'middle')
line(65,936,1475,936)
text(70,987,'The orange curve preserves the original result. The other curves test the role of the reference phase.',mid,24)
text(70,1041,'R306   /   resolution 60   /   second short wave   /   original dynamics   /   no fitted frequency shift',teal,23,700)
save('precision')
