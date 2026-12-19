from plot import *
v=json.loads(Path('results.json').read_text())['records']
text(72,80,'Do packets moving at the same mean speed tick at the same rate?',ink,43,700)
text(72,139,'At each target speed we adjusted the launch gradient using only position measurements, then ran new trials.',mid,25)
groups=[('light',blue,'0.8 × amplitude'),('control',teal,'Original amplitude'),('heavy',warm,'1.2 × amplitude')]
for j,(name,col,title) in enumerate(groups):key(78+365*j,212,col,title)
for j,target in enumerate((14,18)):
 left=126+725*j
 text(left,302,f'Target speed {target/100:.2f}',ink,30,700)
 rows=[v[f'{name}_{target}_2'] for name,_,_ in groups]
 vals=[x['late']['phase_ratio'] for x in rows]
 low=.955
 high=1.
 Y=lambda val:780-406*(val-low)/(high-low)
 X=lambda speed:left+280+(speed-target/100)*280/.002
 for n in range(0,12):
    y=1-n*.01
    if y<low:break
    line(left,Y(y),left+560,Y(y));text(left-11,Y(y)+7,f'{y:.2f}',mid,19,400,'end')
 for n in (-.002,0,.002):
    x=X(target/100+n)
    line(x,374,x,780,mid if n==0 else grid,1,'6 5')
    text(x,819,f'{target/100+n:.3f}',mid,21,400,'middle')
 y0=math.sqrt(1-(target/100)**2)
 line(left,Y(y0),left+560,Y(y0),mid,3,'9 5')
 for x,(_,c,name) in zip(rows,groups):
    z=x['late'];u,w=X(z['W']),Y(z['phase_ratio'])
    dot(u,w,c,9)
    text(u+24,w+7+(-9 if c==teal else 10 if c==warm else 0),f"{z['phase_ratio']:.4f}",c,23,700)
 text(left+270,875,'Measured late speed',mid,23,400,'middle')
text(72,952,'Height gives each moving rate divided by its own stationary rate. The dashed line is the speed-only estimate.',mid,25)
text(72,1016,'Each run uses R = 20. The runs match mean speed over the second half. Energies and accelerations can differ.',ink,24)
save('matched')
