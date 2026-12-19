from pathlib import Path
import json
def lines(name):return [x.split()for x in Path(name+'.log').read_text().splitlines()]
def data(name):return [list(map(float,x))for x in lines(name)]
m=data('modes')
assert len(m)==36 and max(abs(x[6]+x[7])for x in m)<1e-13
assert max(abs(x[-1])for x in data('lattice'))<1e-8
u=[list(map(float,x[1:]))for x in lines('nodes') if x[0]=='wall'and float(x[2])==480]
assert len(u)==5
for i in (0,5): print('extrapolation',i,(4*u[-1][i]-u[-2][i])/3)
z=json.loads(Path('results.json').read_text())
assert len(z)==17
for k in ['L1','L1.084','L1.125','Q0.005_1','Q0.01_1']:
 print(k,z[k]['core'][1]/z[k]['core'][0])
for i,k in enumerate(['Q0.01_1','Q0.005_1','P0.0','F0.01_1','F0.005_1','F0.0_1']):
 t=lines('short')[3*i];assert t[0]==k
 if i%3==2:continue
 h=.25 if i<3 else .125
 V=[x for x in data('second') if x[1]==480 and x[2]==h][0][6]
 y=[x for x in data('third') if x[1]==480 and x[2]==h][0]
 A=float(t[1]);coeff=float(lines('short')[3*i+1][-1])
 print(k,'2ω 3ω VELOCITY, POWER measured/predicted',float(t[2])/A**2/V,float(t[3])/A**3/y[3],coeff/y[6])
 assert abs(coeff/y[6]-1)<.04
