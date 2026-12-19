from run import *
jobs=[config('dt',0,dt=.05,T=20000),config('h',0,h=.5,T=20000),config('rotatedt',1,dt=.05,T=20000),config('rotateh',1,h=.5,T=20000),config('far',0,edge=1200,L=1400,c=.01,T=20000),config('rotatefar',1,edge=1200,L=1400,c=.01,T=20000)]
if __name__=='__main__':
    with ThreadPoolExecutor(6) as p:list(p.map(run,jobs))
