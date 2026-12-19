from score import load
import numpy as np
def compare(tag):
    E,F=load(tag,1200)
    print(tag,'E radial shell integrated flux ledger .25M to 1.25M')
    def flux(radius,kind):
        A=F[(F[:,0]>=250000)&(F[:,1]<=1250000)&(F[:,2]==radius)&(F[:,3]==0)&(F[:,4]==kind)]
        return A[:,6:11]*1e5
    def residual(begin,end):
        diff=flux(begin,0)-flux(end,0)
        carrier=flux(begin,1)-flux(end,1)
        j={150:2,400:3,1200:4}
        Ehalo=E[500:2501:200,j[end]]-E[500:2501:200,j[begin]]
        print('radii',begin,end)
        values=np.column_stack((np.diff(Ehalo),diff[:,0],carrier[:,1],diff[:,1:4],diff[:,0]-carrier[:,1]-diff[:,1]))
        print('delta_Eshell flux_in_minus_out carrier second above below other')
        for t,row in enumerate(values):
            print('%dk'%(250+100*t),*['%.7g'%x for x in row])
        print('sum',*['%.7g'%x for x in values.sum(0)])
        print('endpoint shell',Ehalo[0],Ehalo[-1])
    residual(150,400)
    residual(400,1200)
if __name__=='__main__':
    compare('npair')
    compare('nsel')
