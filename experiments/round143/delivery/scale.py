import run as m
s=m.source().replace('d!=8','d!=16').replace('1.6)*launch/(c*dt)','1.6)*launch/(2*c*dt)')
m.source=lambda:s
jobs=[(16,1,a,b,s,1,g,120,.15,1,19.5)for a,b,s,g in [(-1,-1,0,.001),*[(2,i,1,.001)for i in range(-1,5)],(-1,2,1,.001),(-1,-1,1,.001),*[(2,i,1,0)for i in range(5)]]]
m.run(jobs,'scale')
