from poles import *
if __name__=='__main__':
 from concurrent.futures import ProcessPoolExecutor
 jobs=[(i/1000,1,500,4,round(2.9-.013*(i-407),4)) for i in range(410,415)]
 jobs+=[(i/1000,1,500,4,round(1.56+(.81765014-.67249851)/(.4156269377774534-i/1000),5)) for i in range(407,415)]
 with ProcessPoolExecutor(2) as pool:list(pool.map(solve_case,jobs))
