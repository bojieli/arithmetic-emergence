from score import *
x=load('main')
# Maximize common linear transfer using only known sign-balanced training scenarios.
train=np.arange(48)%8<4
center=x[:,:24].mean((1,2))
common=fit(x[train,:24])
recenter=fit((x[train,:24]-center[train,None,None,:]))
print('family common recenteredBias centeredFit individual excessAboveChance')
for j in range(6):
    vals=[]
    for i in range(8*j+4,8*j+8):
        u=x[i,24:]
        z=fit(x[i,:24])
        y=[test(u,v).mean() for v in [common,(center[i],common[1]),(center[i],recenter[1]),z]]
        vals.append(y)
    rows=np.mean(vals,axis=0)
    print(j,*np.round(rows,6),round((rows[2]-.5)/(rows[3]-.5),4))
# Exact Bayes upper bound if test launch known and any affine readout allowed.
# Pairwise nearest mean bound for an affine parity detector via Gaussian L2 TV
# any linear decoder with zero threshold? Instead compute a signal-only oracle
# known baseline and no leakage. Keep within demonstrative definition.
print('family noisecrossover@90 medians, individual training with frozen 24 cases')
for j in range(6):
    vals=[]
    for i in range(8*j,8*j+8):
        a=1e-5;b=.02
        for _ in range(18):
            t=(a+b)/2
            if score(x[i],t).mean()>=.9:a=t
            else:b=t
        vals.append(a)
    print(j,*np.round([min(vals),np.median(vals),max(vals)],7))
