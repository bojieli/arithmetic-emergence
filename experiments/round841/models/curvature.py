from compare import *
def score():
    tests=[]
    for lo,hi,clock,tracker in variants():
        a=records(lo,hi,clock,tracker)
        for i in range(3):
            for regime,j,k in [('kick',6,9),('boost',3,0)]:
                l,h=a[j+i],a[k+i]
                C=h['x']/l['x']
                delta=((1-h['r'])/(1-l['r']))/C-1
                scale=np.sqrt(1+delta)-1
                row=dict(lo=lo,hi=hi,clock=clock,tracker=tracker,tag=l['tag'],regime=regime,
                         delta=delta,linearSpeedBias=scale)
                for name,(F,inv) in laws.items():
                    r=F(C*inv(l['r']))
                    row[name]=r-h['r']
                tests.append(row)
    save('curvature',tests)
    return tests
if __name__=='__main__':
    t=score()
    for reg in ['kick','boost']:
        print(reg,'low → high transfer: delta dV/V',*laws)
        for z in t:
            if z['regime']==reg and (z['lo'],z['hi'],z['clock'],z['tracker'])==(40,200,'causal','primary'):
                print(z['tag'],*(f'{v:.7f}'for v in list(z.values())[6:]))
        print('ranges over 57*3')
        for k in ['delta','linearSpeedBias',*laws]:
            a=[z[k]for z in t if z['regime']==reg]
            print(k,min(a),max(a))
