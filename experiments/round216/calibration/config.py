from base import *
cases={'small':(520,1),'medium':(1040,2),'fine':(1560,3),'wide':(600,1)}
radii=(0,12,24,36)
if __name__=='__main__':
 n,d=cases[sys.argv[1]]
 re,im,cell=prep(d)
 print(n,d)
 print(0,re,im,*cell)
