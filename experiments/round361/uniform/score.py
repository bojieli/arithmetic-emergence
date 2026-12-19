from statistics import mean
M=[list(map(float,l.split()))for l in open('raw.txt')]
assert len(M)==90 and len(set(tuple(q[:7])for q in M))==90
print('nt amplitude count maxrawerror maxcorrected maxshell maxdrift maxreversal')
for n,e in [(120,.01),(240,.01),(240,.005)]:
 R=[q for q in M if q[5:7]==[n,e]]
 print(n,e,len(R),*[max(abs(q[j]-q[0]-q[1])for q in R)for j in [7,8]],*[max(q[j]for q in R)for j in [10,11,12]])
print('a b min max corrected, mean shell signal at r1 twist')
for a in [-1,0,1]:
 for b in [-1,0,1]:
  R=[q for q in M if q[:4]==[a,b,1,1]and q[6]==.005]
  print(a,b,min(q[8]for q in R),max(q[8]for q in R),mean(q[9]for q in R))
R=[list(map(float,l.split()[1:]))for l in open('ex.txt')if l.startswith('rule')]
assert len(R)==54
print('max tangent error',max(q[6] for q in R),'max finite error',max(q[-1]for q in R))
for t in (0,1):
 A=[q for q in R if q[0]==t]
 print('twist',t,'uniform',sum(q[3]==0 for q in A),'opposite',sum(q[4]<0<q[5] for q in A))
 print(next(q for q in A if q[1:4]==[.25,0,-.0625]))
