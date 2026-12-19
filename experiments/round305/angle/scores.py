from measure import *
M=2+core.eta+1/core.eta
f=.02*(M-2)*2*M
b=-.0008*(2*M+(M-2)*(M+2))
B=-1/(12*c*c)+(2*b+f*f/3)*(1+kap)**2/(.64*c**4)
ax=.72*B
print('quartic, axial, ratio',B,ax,.0096/(.0096-ax))
rows=[list(map(float,l.split())) for l in open('data.txt')]
assert len(rows)==24 and min(abs(row[2])for row in rows)>1e-8
for p in [0,.5,1,1.5]:
 z=[r for r in rows if r[0]==p]
 print('power',p,'response ratio',z[-1][5],'defect',z[-1][8],'recoil error',z[-1][9])
 assert abs(z[-1][3]-ax)<2e-6 and z[-1][8]<3e-6 and z[-1][10]<1e-12
 if p==1:assert abs(z[-1][5]-.0096/(.0096-ax))<2e-6
t=[list(map(float,l.split())) for l in open('times.txt')]
assert len(t)==12 and t[-2][4]<3e-5 and .298<t[-1][4]<.299
