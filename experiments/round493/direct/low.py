from ax import *
def low():
 for h in (1,.75):
    for w in (.394591845,.407):
        for v in (.04,.08):yield(w,v,h,.025,'kick')
        for v in (.3,.5):yield(w,v,h,.025,'velocity')
if __name__=='__main__':
 with ThreadPoolExecutor(2) as pool:list(pool.map(run,low()))
