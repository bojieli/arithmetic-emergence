from direct import *
if __name__=='__main__':
 jobs=[(0,.41285236),(2,.41266394),(0,.41296236),(2,.41269394),(1,.41455),(3,.413285)]
 with ProcessPoolExecutor(2) as pool:list(pool.map(run,jobs))
