import json,math
from pathlib import Path
all_rows=json.loads(Path('refined.json').read_text())
for x in all_rows:
 print(x['h'],x['z'],'monotonicity margin',min(x['shape_neg']['margin'],x['shape_pos']['margin']),'error',list(x['errors'].values())[-1][0])
 assert abs(x['cost_pos']['change']-x['cost_neg']['change'])<1.e-10
 assert x['residual']<1.e-8
 assert max(list(x['errors'].values())[-1])<1.e-7
z=all_rows[2]
assert z['h']==.0625 and z['z']==0.
c=math.sqrt(1.0000092692679048*(1+.20890894205034952))
radii=[c*t for t in range(4,33,4)]
y=(1+math.sqrt(7))/2
neg=math.exp(-y)*(2*y+2*y*y-1)
h=z['h']
def slope(r):return r/18**2*math.exp(-.5*(r/18)**2)
margin=min(min(slope(r-h),slope(r+h))-abs(b)/r*(1 if b>=0 else neg) for b,r in zip(z['negative'],radii))
assert margin>.00118 and abs(margin-z['shape_neg']['margin'])<1.e-10
assert max(abs(x) for x in z['shape_neg'].values())<.1
print('shape',z['shape_neg'],'energy',z['cost_neg'])
x=json.loads(Path('held.json').read_text())
w=max(abs(a-b) for k,row in x['131072'].items() for a,b in zip(row,x['262144'][k]))
assert abs(x['262144']['offset/0.1'][-1])>.1
print('held maximum resolution change',w)
for k,row in x['262144'].items():print(k,'max',max(map(abs,row)))
a=(math.sqrt(3)-1)/2
shell=max(abs(b)/r for b,r in zip(z['negative'],radii))*h*math.exp(-a)*math.sqrt(a/(1+a))
def F(r,end):
 if r>=end:return 0.
 if r<=38:return math.exp(-.5*(r/18)**2)
 t=(end-38)*(1/(r-38)-1/(end-r))
 return math.exp(-.5*(r/18)**2)/(1+math.exp(min(-t,700)))
M=120000
taper=max(abs(F(x,50)-F(x,z['end'])) for i in range(M+1) for x in (38+12*i/M,))
bound=taper+6/M*2*(.034+.108*8/(z['end']-38))
print('shell',shell,'outer taper',taper,'taper bound',bound)
assert max(shell,bound)<.000222
