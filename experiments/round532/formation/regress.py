from qscore import *
s=[z for z in derive() if z['ch']==1]
assert len(s)==16
w=np.array([x['observed'] for x in s])
print('constant',np.median(w),np.median(w[::2]))
for k in list(s[0])[4:]:
    a=np.array([x[k] for x in s])
    p=np.polyfit(a,w,1)
    v=np.zeros_like(w)
    for i in range(len(w)//2):
        z=np.arange(len(w))//2==i
        v[z]=np.polyval(np.polyfit(a[~z],w[~z],1),a[z])
    print(k,*p,'heldout median',np.median(abs(v-w)),'raw median',np.median(abs(a-w)),'heldout 0.001',sum(abs(v/w-1)<.001))
