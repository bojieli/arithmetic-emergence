from freeze import *
slice_=slice(992,1073)
def mean(z):return z[slice_].mean(0)
def run():
    for q in 'lmp':
        odd,even,field,quadratic=forecast(q)
        o,e=actual(q)
        print(q,'obs / predicted odd, even, field, quadratic')
        for v in (o,odd,e,even,field,quadratic):print(mean(v).round(5))
        for i in range(1,5):
            print('coarse',i,mean(forecast(q,f'1.0_0.0625_{i}')[1]).round(5))
        for k in [(155,707),(740,1072)]:
            sel=slice(k[0],k[1]+1)
            print('even field RMS',k,np.mean(np.stack([e[sel],e[sel]-even[sel]])**2,1)**.5)
if __name__=='__main__':run()
