import single,widegrid as extended
from single import *
def receiver(tag):
    name={'a':'0.394591845','b':'0.407','c':'0.38798','d':'0.3894'}[tag]
    f=np.load('../../round488/array/native_'+name+'_4.npz')
    single.X=extended.X=CubicSpline(f['r'],f['X']-1)
    single.P=extended.P=CubicSpline(f['r'],f['P'])
    single.B=extended.B=charge(tag)
    single.case.cache_clear()
if __name__=='__main__':
    receiver('a')
    for tag in 'bcd':
        predict(220,tag)
        extended.run(220,tag,9,prefix='a')
