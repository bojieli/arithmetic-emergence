from acoustic import *
def check(tag,k):
    step=1e-5
    w,g,u,e,i,v=lowest(tag,k)
    a=lowest(tag,k+step,v)
    b=lowest(tag,k-step,v)
    num=(a[0]-b[0])/(2*step)
    print(tag,k,'group, derivative, diff',g,num,abs(g-num),flush=True)
for z in ['tour','pal','cube','uniform']:
    check(z,.48)
check('tour',1.25)
check('cube',1.25)
