import numpy as np
from pathlib import Path
m=lambda x:np.median(x,axis=0)
def read(f,t=70000):
 a=np.loadtxt(f)
 assert np.all(np.isfinite(a)) and np.array_equal(a[:,0],np.arange(0,t+1,50))
 return a
a=read('l2_h2_dt.2_free0.txt')
b=read('l2_h1_dt.05_free0.txt',40000)
print('full fine-grid archive max error')
ref=np.loadtxt('../../round654/formation/gaussian_1e-05_.05.txt',max_rows=81)
print(abs(b[::10,1:4]-4*np.pi*ref[:,5:8]).max(0))
print('R100 tangent relative to launch over 30–35 35–40 30–40')
for x in [a,b]:
 y=x[600:800,5]/x[600,5]
 print(m(y[:100]),m(y[100:]),m(y),np.max(y),np.mean(x[600:800,2]))
for f in ['l1_h2_dt.2_free0.txt','l1_h2_dt.2_free0_wide.txt','l1_h2_dt.1_free0.txt']:
 y=read(f)[600:];x=y[:,5]/y[0,5]
 print(f,'minimum cosine',min(y[:,7]),'medians',m(x[:100]),m(x[700:800]),'ratio',m(x[700:800])/m(x[:100]))
for f in ['l1_h2_dt.2_free0.txt','l3_h2_dt.2_free0.txt','l2_h2_dt.2_free1.txt','l1_h2_dt.2_free0_wide.txt']:
 assert np.array_equal(read(f)[:,:4],a[:,:4])
x=np.loadtxt('free3.csv',delimiter=',')
assert np.max(abs(x[0,1:]-read('l3_h2_dt.2_free0.txt')[600,4:7]))<1e-8
print('R100 late amplitude fractions and ratios vs vacuum')
for l in [2,3]:
 y=read(f'l{l}_h2_dt.2_free0.txt')[600:]
 z=read('l2_h2_dt.2_free1.txt')[600:,5] if l==2 else x[:,2]
 print(l,m(y[700:800,5])/y[0,5],m(z[700:800])/z[0],m(y[700:800,5])/m(z[700:800]))
