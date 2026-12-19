from grid import *
from concurrent.futures import ThreadPoolExecutor
def tests():
 s,d=map(int,open('selected.txt').read().strip().split('d'));T=2*s+d+120
 for w in [.394591845,.407]:
    for h,dt,L in [(1,.025,T//2+230),(.5,.025,T//2+230),(1,.05,T+100)]:
        yield (w,h,dt,L,s,.016,d,[0],f'{s}d{d}',T,0)
    for L in [500,700]:
        for S,v,D,times,k in [(2100,.008,160,allm,'all'),(2100,.008,2005,[0],'allwide')]:
            yield (w,1,.05,L,S,v,D,times,k,6325,1)
if __name__=='__main__':
 from lock import allm
 with ThreadPoolExecutor(10) as p:list(p.map(search,tests()))
