from score import *
def pick(rows,h,m=1,b=1,r=8,a='1'):
 return next(z for z in rows if z['h']==h and z['A']==a and z['mode']==b and z['div']==r and z.get('moving',m)==m)
def order(rows,key):
 return np.log2(pick(rows,1/16)[key]/pick(rows,1/32)[key])
assert len(fields)==84 and min(z['step_min'] for z in fields)>0 and max(z['step_max'] for z in fields)<np.pi
print('all clocks, max relative drift',len(fields),max(z['drift'] for z in fields))
for key in ['phase_edge','x_norm','v_norm','g_norm']:
 print('last order',key,order(fields,key))
 assert 1.95<order(fields,key)<2.05
for key in ['whole','worst']:
 print('h² extrapolation',key,(4*pick(rates,1/32)[key]-pick(rates,1/16)[key])/3)
 print('1/64 amplitude extrapolation',key,(4*pick(rates,1/16,a='0.015625')[key]-pick(rates,1/8,a='0.015625')[key])/3)
for h in [1/8,1/16]:
 print(h,'halving time step, worst change',pick(rates,h)['worst']-pick(rates,h,r=16)['worst'])
 print(h,'relative phase response change',pick(fields,h)['phase_edge']/pick(fields,h,r=16)['phase_edge']-1)
