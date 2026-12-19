import numpy as np,sys
from scipy.integrate import cumulative_simpson
from pathlib import Path
sys.path.insert(0,'../../round1319/feedback')
from series import pairs,m,M
p=Path('direct.bin')
if not p.exists():p=p.with_suffix('.part')
n=p.stat().st_size//(383*8)
raw=np.fromfile(p,dtype='<f8',count=n*383).reshape(n,383)
ref=np.memmap('../../round1321/flux/case3.bin',dtype='<f8',mode='r',shape=(9601,383))
err=abs(raw[:,8:258]-ref[:n,8:258]).max()
print('through',raw[-1,0],'replay',err)
assert err<1e-10
P=pairs[3]
def proj(x):return x@(P[::2]+1j*P[1::2]).T/125
q=proj(raw[:,8:133]);v=proj(raw[:,133:258]);z=q-1j*v/m
X=raw[:,8:133]+1
graph=proj(-.5*X*((X*X)@M))
spatial=.95*(proj(raw[:,258:])-2*q)
phase=np.unwrap(np.angle(z),axis=0)
def windows(x):return x[4800:]-x[2400:-2400]-(x[2400]-x[0])
def expand(r):return np.column_stack((r,r[:,0]-r[:,1]))
den=phase[2400]-phase[0]
def term(force):
 return expand(windows(cumulative_simpson(-(force/(m*z)).real,dx=.5,axis=0,initial=0))/den*1e6)
true=expand(windows(phase)/den*1e6)
space=term(spatial)
closure=true-space-term(graph+m*m*q)
print('max direct closure ppm',abs(closure).max(axis=0))
assert abs(closure).max()<10
for i,k in enumerate(['ordinary','central','pair']):
 j=abs(true[:,i]).argmax()
 print(k,2400+j/2,true[j,i],space[j,i])
if n==9601:
 sys.path.insert(0,'../../round1324/rates')
 from deriv import derivative
 diff=space-term(derivative(v,12)-graph)
 print('max diff ppm',abs(diff).max(axis=0))
 assert abs(diff).max()<5
