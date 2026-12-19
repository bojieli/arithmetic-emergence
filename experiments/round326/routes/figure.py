from plot import *
z=json.loads(Path('results.json').read_text())
text(60,66,'Arithmetic fixes where an interaction can appear',ink,43,700)
text(60,121,'Tripling every input label preserves addition on both rings. The measured amplitudes still change.',mid,26)
text(65,209,'Two ways to reach label 4',ink,30,700)
text(775,209,'Peak after tripling ÷ original peak',ink,30,700)
def node(x,y,s,c):
    a.append(f'<circle cx="{x}" cy="{y}" r="40" fill="{c}"/>')
    text(x,y+11,s,bg,33,700,'middle')
def arrow(x,y,u,v,c):
    L=math.hypot(u-x,v-y);dx=(u-x)/L;dy=(v-y)/L
    ex=u-46*dx;ey=v-46*dy
    line(x+43*dx,y+43*dy,ex,ey,c,4)
    for h in [-10,10]:line(ex,ey,ex-15*dx+h*dy,ey-15*dy-h*dx,c,4)
for y,k,l in [(364,1,3),(604,2,2)]:
    c=teal if k==1 else blue
    node(143,y,k,c);node(316,y,l,c);text(231,y+12,'+',ink,40,700,'middle')
    arrow(375,y,592,y,c);node(592,y,'4',c)
    text(366,y+95,f'After tripling     {k*3} + {l*3} = 12',c,24,700,'middle')
text(65,786,'Both products feed the same spatial mode.',mid,24)
text(65,829,'Changing input phases separates their',mid,24)
text(65,862,'amplitude dependence.',mid,24)
cols=[teal,violet]
key(776,273,teal,'n = 32');key(1070,273,violet,'n = 48')
X=lambda v:907+495*math.log(2*v)/math.log(50)
for v in (.5,1,2,5,10,20):
    x=X(v);line(x,318,x,814,ink if v==1 else grid,2,'7 4' if v==1 else '')
    text(x,855,str(v)+'×',mid,21,400,'middle')
for j,h in enumerate((0,2,4)):
    y=399+157*j
    text(823,y+8,['B²','A²B','A⁴'][j],ink,28,700,'middle')
    for l,n in enumerate((32,48)):
        r=next(x for x in z if x['group']=='triple' and x['n']==n and x['level']==1 and x['order']==h and x['drop']==0)
        v=r['peak_ratio'];pred=r['pred_ratio']
        py=y-21+l*42
        line(X(1),py,X(v),py,cols[l],6);dot(X(v),py,cols[l],10)
        line(X(pred),py-14,X(pred),py+14,ink,4)
        text(X(v)+13 if v>=1 else X(v)-13,py+7,f'{v:.2f}',cols[l],20,700,'start' if v>=1 else 'end')
line(63,925,1473,925)
text(63,981,'Dots are measurements. Dark ticks are predictions from the field equation. The dashed line marks no change.',mid,23)
text(63,1040,'R326   /   q and 2q inputs   /   12 initial phases   /   lower amplitude   /   original law',teal,23,700)
save('routes')
