from transfer import *
for h in ('.04','.08'):
 for D in [200,240]:
    try:
        def old(tag):
            a=np.loadtxt(f'../../round759/zero/tour_{tag}_{h}_440_2.txt')
            return a[a[:,2]==36].reshape(441,-1,8)
        pair=old(f'pair{D}')
        one=old('iso')
        a=np.loadtxt(f'../../round762/emission/tour_pair{D}_{h}_440_2.txt')
    except FileNotFoundError as e:print('missing',e.filename);continue
    y=drift(pair,one)
    H=-a[:,2:3]
    F=c*cum(H)+c*c/D*cum(cum(H))
    stat=c*c/D*cum(cum(H))
    tau=440-D/c
    P=.5*tau*tau*c**3*Q[0]/D**2+tau*c*c*Q[0]/D
    print('R759',h,D,'WW right motion',y[1],'static integral',stat[-1,0],'probe integral',F[-1,0],'point',P,'probe excess',y[1]/F[-1,0]-1,'probe phase estimate',-np.polyfit(t[390:],cum(H)[390:,0],1)[0],'shift',slope(pair)[1]/slope(one)[0]-1)
