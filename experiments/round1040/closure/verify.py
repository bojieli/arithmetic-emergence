from motion import *
folders[1041]='return'
prim={1:np.array([1.47600961+.00195,.00966510,21.8491]),-1:np.array([-1.47520954-.00195,.00456245,12.2223])}
for n in [998,1006,1018,1041]:
    for j,vol in [(1,False),(0,False),(2,False),(1,True)]:
        for sign,tag in [(1,'plus'),(-1,'minus')]:
            try:curve=record(n,tag,j,vol)-record(998,'rest',j,vol)
            except FileNotFoundError:continue
            x=vals(curve)
            print(n,j,vol,tag,*x,'passes',abs(x[0]/(sign*1.5297681)-1)<.05,abs(x[1])<.03,abs(x[2])<50)
            if n==1041 and not vol and j==1:print('difference from primary',x-prim[sign])
