def rows(file):
 d={}
 for line in open(file):
  a,r,s,t,*x=map(float,line.split())
  assert (a,r,s,t) not in d and x[3]>.1 and x[4]<1e-12
  d[a,r,s,t]=x
 assert len(d)==66
 return d
for name in ['results.log','matched.log']:
 d=rows(name)
 print(name,'min q, max mean drift, max energy errors',min(v[3] for v in d.values()),*[max(v[i] for v in d.values()) for i in (4,5,6)])
 for s in [0,1181,1182]:
  x=[d[.2,r,s,1][0] for r in (8,16,32,64,128)]
  y=d[.2,128,s,1]
  print(s,*x,'constant',y[1],'ratios',y[1]/x[-1],x[1]/x[-1],'half step',d[.2,128,s,2][0])
  assert y[1]/x[-1]>5 and x[1]/x[-1]>3
 z=d[.02,128,0,1][2]/d[.01,128,0,1][2]
 print('doubling',z)
 assert 3.5<z<4.5
 for t in (1,2):print('energy at 128',t,max(d[a,128,s,t][5] for a in (.02,.2) for s in (0,1181,1182)))
