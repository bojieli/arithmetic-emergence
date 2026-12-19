from run import *
jobs=[config('odd',0,seed=3),config('y2',0,seed=2),config('w',0,mode='w'),config('strong',0,eps=.001),config('native',-1,T=20000),config('rotatehalf',1,eps=5e-7)]
if __name__=='__main__':
    with ThreadPoolExecutor(6) as p:list(p.map(run,jobs))
