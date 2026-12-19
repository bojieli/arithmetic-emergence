from gpu import launch
def configs():
    # Compare the two primitive phases straddling the five-sheet phase.
    for p in [20,40,80,160]:
        m=max(p,80)
        for r in [p//5-1,p//5,p//5+1]:
            for ax in (0,2):
                yield m,m+1,p,r,1,ax,5,32,.08
    # Independent time convergence at either side of the coarse phase.
    for p in [40,80]:
        for r in [p//5-1,p//5+1]:
            for d in [10,20]:
                yield 80,81,p,r,1,0,d,32,.08
if __name__=='__main__':launch('neighbors.txt',configs())
