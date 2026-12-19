from ranging import *
c=Range()
for mode in ['primary','quadratic','linear']:
    for i in range(16):
        q=np.load('template%d_0.npz'%i)
        L,R=q['left'].item(),q['right'].item()
        d,l,r,b,y,*rest=c.fit(q['raw'][400:1081],mode)
        print(mode,i,d,d-270,max(abs(l-L),abs(r-R)),y-q['net'][1],*rest)
