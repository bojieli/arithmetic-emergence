import json
def rows(name):
 return [list(map(float,l.split())) for l in open(name+'.txt')]
L={(d,n,l):values for d,n,l,N,*values in rows('lattice')+rows('extra')}
u=json.load(open('continuum.json'))
assert abs(u['0.04']-u['0.02'])<1e-7
for n,l in [(2,256),(4,128)]:
 s=L[2,n,l][0]-L[2,n,l/2][0]
 print('IR 2D',n,s,u[f'd2_per_doubling_n{n}'])
 assert abs(s-u[f'd2_per_doubling_n{n}'])<1e-5
vals=[L[3,n,l][0] for n,l in [(2,4),(4,6),(8,8),(16,12),(32,16)]]
print('3D joint',vals,u['0.02'])
assert all(x>y for x,y in zip(vals,vals[1:]))
assert abs(vals[-1]/u['0.02']-1)<.011
s=L[4,32,4][0]-L[4,16,4][0]
print('UV 4D',s,u['d4_per_doubling'])
assert abs(s/u['d4_per_doubling']-1)<.02
for d,j in [(2,128),(3,16)]:
 x=[v for a,l,t,v in rows('transient') if a==d]
 print('late raw',d,x[-1]-x[-2])
 if d==2:assert abs(x[-1]-x[-2]-u['d2_per_doubling_n2'])<1e-4
 else:assert abs(x[-1]-x[-2])<.01
charged=rows('charged')
assert min(x[1] for x in charged)>.3 and abs(charged[-1][2]-charged[-2][2])<1e-10
print('checked')
