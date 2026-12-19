import numpy as np, math
# rebuild the 25-cell twisted Laplacian (x mod 5, z mod 5), as in round438
N=5
M=np.zeros((25,25))
def idx(x,z): return (x%5)*5+(z%5)
for x in range(5):
    for z in range(5):
        i=idx(x,z)
        M[i,i]+=6.0/8
        # x-axis hops (untwisted)
        for dx in (1,-1): M[i,idx(x+dx,z)]-=1.0/8
        # z-axis hops (untwisted)
        for dz in (1,-1): M[i,idx(x,z+dz)]-=1.0/8
        # y-axis hop twists the counter z -> z + x
        M[i,idx(x,z+x)]-=1.0/8
        M[i,idx(x,z-x)]-=1.0/8
ev=np.linalg.eigvalsh(M)
print("M0 (25-cell) eigenvalues and sqrt:")
seen=[]
for v in ev:
    if not any(abs(v-s)<1e-10 for s in seen):
        seen.append(v); m=math.sqrt(max(v,0))
        print("   mu=%.8f   sqrt(mu)=%.6f   mult=%d" % (v, m, int(np.sum(np.abs(ev-v)<1e-10))))
print()
print("closed forms from round438:")
for s,lab in ((( 5-math.sqrt(5))/16,"(5-sqrt5)/16"),((5+math.sqrt(5))/16,"(5+sqrt5)/16")):
    print("   %-14s = %.8f   sqrt = %.6f" % (lab, s, math.sqrt(s)))
print()
print("targets used in the beat prediction:  m1=0.3594  m2=0.4156")
for t,lab in ((0.3594,"m1"),(0.4156,"m2")):
    print("   %s^2 = %.8f" % (lab, t*t))
    hits=[v for v in seen if abs(math.sqrt(max(v,0))-t)<3e-3]
    print("      matches an M0 eigenvalue sqrt: %s" % (["%.6f"%math.sqrt(h) for h in hits] or "NONE"))
