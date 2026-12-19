from plot import *
r=json.loads(Path('results.json').read_text());d={a['name']:a for a in r}
text(67,84,'Why does the phase slow down at the moving center?',ink,47,700)
text(67,143,'The measured shift combines local field evolution and the changing position at which the phase is read.',mid,26)
key(74,222,blue,'Local evolution')
key(466,222,warm,'Movement of the center')
key(1000,222,teal,'Observed shift')
text(75,314,'Rate change as a percentage of the matched rest frequency',ink,30,700)
X=lambda z:1022+31*z
for x in range(-18,13,3):
 line(X(x),400,X(x),864,mid if x==0 else grid)
 text(X(x),374,x,mid,23,400,'middle')
for j,idx in enumerate((6,10,15)):
 y=466+j*155;z=d['control_20_'+str(idx)]
 text(73,y+8,f'Gradient {idx/100:g}',ink,25,700)
 for l,(value,c) in enumerate([(z['lab'],blue),(z['differential']['translation'],warm),(z['shift'],teal)]):
    h=y+34*(l-1);p=X(100*value)
    line(X(0),h,p,h,c,19)
    text(p+(12 if value>=0 else -12),h+7,f'{100*value:+.2f}%',c,22,700,'start' if value>=0 else 'end')
text(72,932,'The two contributions are calculated from the same trajectory. Their sum gives the observed shift.',ink,26,700)
text(72,990,'R = 20. Each step averages the local field change at the two positions occupied by the moving center.',mid,24)
text(72,1035,'This accounts for a measured phase history. Forecasting it requires knowing how the field evolves.',mid,24)
save('phasebudget')
