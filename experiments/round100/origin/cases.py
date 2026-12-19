# Box M, L, q, preload, source amplitude, X,Y,W center, wave e,
# phase A,B, W phase modulation, relative linear drive slope, source type.
def cases():
    out=[]
    def add(m,L,q,t,s,x,y,w,e=10,p=0,r=0,mod=0,slope=0,shape=0):
        out.append((m,L,q,t,s,x,y,w,e,p,r,mod,slope,shape))
    add(100,24,1,32,2,0,0,0)
    add(100,24,1,32,2,0,1,0)
    add(100,24,1,32,2,0,12,0)
    add(100,24,1,32,2,0,0,0,e=2.5)
    add(100,24,1,32,2,0,12,0,e=.25)
    # Unseen offsets with the same law and unshifted carrier.
    add(100,24,1,64,-2,3,1,7)
    add(120,36,-1,64,2,-17,11,-24)
    add(120,48,2,96,-2,8,-9,47)
    add(120,36,0,64,2,-3,13,64)
    add(120,36,1,96,-2,16,7,-41,shape=1)
    add(120,48,1,96,2,-21,17,34,shape=2)
    add(400,84,1,216,2,0,1,0)
    add(400,84,1,216,2,33,12,52)
    add(400,84,-1,216,-2,-4,17,-137)
    # Phase, modulation, source stability controls.
    for p in (.03,.08,.10):
        add(120,36,1,64,2,19,7,23,p=p,r=-p)
    for d in (.02,.10,.25):
        add(120,36,1,64,2,19,7,23,mod=d)
    for slope in (1.e-6,1.e-4,.01):
        add(120,36,1,64,2,19,7,23,slope=slope)
    add(120,36,1,31,2,19,7,23)
    add(120,36,1,64,2,19,7,23)
    return out
