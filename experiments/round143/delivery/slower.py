import run as m
s=m.source().replace('c*dt*(n-i)-4-4*dt','0.8*c*(dt*(n-i)-.5)-4-4*dt')
assert '0.8*c*(dt*' in s
m.source=lambda:s
jobs=[(8,1,a,b,s,1,g,120,.15,1,19.5)for a,b,s,g in [(-1,-1,0,.001),*[(2,i,1,.001)for i in range(-1,5)],(-1,2,1,.001),(-1,-1,1,.001),*[(2,i,1,0)for i in range(5)]]]
m.run(jobs,'slower')
