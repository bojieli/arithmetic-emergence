import gpu
def configs():
    for v in (.4,0):
        for d in (40,80):
            yield 20,20,241,4,1200,v,.01,d,3,1e-6,0
        for eps,amp in [(0,1e-6),(0,0),(.01,.0001)]:
            yield 20,20,241,4,1200,v,eps,20,3,amp,0
        yield 10,20,241,4,1200,v,.01,20,3,1e-6,0
if __name__=='__main__':gpu.launch('extra.txt',configs())
