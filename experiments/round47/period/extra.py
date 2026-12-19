from gpu import launch
def configs():
    # Control phase sampling at fixed flux across two amplitudes and sign controls.
    for amp in (.01,.25):
        for p in (5,10,20,40,80):
            for r,c in sorted({(1,p//5),(1,1),(p//5,1)}):
                yield 80,81,p,r,c,0,10,40,amp
    # Long-horizon, time-resolution and nontrivial helical orientations.
    for p in (5,40,80):
        for r,c in sorted({(1,p//5),(1,1),(p//5,1),(1,0)}):
            for d in (10,20):
                yield 80,81,p,r,c,0,d,40,.08
    for r,c in [(1,1),(32,1),(1,32),(1,0),(33,1)]:
        for ax in (0,2):
            yield 160,161,160,r,c,ax,10,48,.08
if __name__=='__main__':launch('extra.txt',configs())
