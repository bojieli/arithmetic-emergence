from receiver import *
for key in ['base','axis','mixed','sixth']:
 def records(path):return [list(map(float,l.split()))for l in open(path)]
 raw=records('fine.txt' if key=='base'else key+'.txt')
 hi=records(key+'-hi.txt')
 assert len(raw)==36 and len(hi)==12
 err=[]
 for d,f in zip(raw[-12:],hi):
  a,b=complex(*d[8:10]),complex(*d[10:])
  A,B=complex(*f[8:10]),complex(*f[10:])
  err.append(abs((B-A)/(b-a)-1))
 print(key,'quadrature relative to paired difference',max(err))
 assert max(err)<.0002
 print('narrow wide',raw[-3][6],raw[-1][6])
 if key!='base':assert raw[-3][6]<5e-6
 if key in ['mixed','sixth']:assert raw[-1][6]<3e-6
 if key!='sixth':
  lines=open('receiver-'+key+'.txt').readlines()
  assert len(lines)==5
  print(lines[0],lines[-1])
