from prepare import *
# Enumerate signed index sums exactly. No wrap can occur through tenth order.
L=tones(128)
assert 10*max(L)+q<N
v={0:[]}
for order in range(1,11):
    v={k+j:a+[j] for k,a in v.items() for j in L+[-i for i in L]}
    if q in v:break
print(order,v[q])
assert order==10
