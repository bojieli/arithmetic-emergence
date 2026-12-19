from collections import defaultdict
d=defaultdict(list)
for line in open('full.txt'):
 m,q,n,b,t,y=map(float,line.split())
 d[m,q,n].append(y)
assert len(d)==18
for (m,q,n),row in d.items():
 expected=2*(.04*.1*.20890894205034952/n**2)**2
 err=max(min(abs(z/expected),abs(z/expected-1)) for z in row)
 assert len(row)==m and err<1e-13 and sum(z<expected/2 for z in row)==1
 print(m,q,n,expected,err)
