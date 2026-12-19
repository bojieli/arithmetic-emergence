from train_lag import *
def data(name,q):
    if name in ('loaded','stripped'):
        z=np.load(f'../../round1008/joint/{name}_{q}_0.0625.npz')
        return [z[key]for key in ('0.0','1.0','-1.0')]
    iso='863/third' if q=='p' else '860/memory'
    return [np.load('../../round'+f+f'_{q}200_.04_1080_2.npy')[:,0]for f in [iso+'/isolated',name+'/pair',name+'/inverse']]
for name in ('loaded','stripped','938/triple','978/halfdrive'):
    qs='lp' if name in ('loaded','stripped') else 'lmp'
    X,Y=map(np.array,zip(*[inputs(*data(name,q)) for q in qs]))
    for short in (True,False):
        w=np.load(f'lag{int(short)}.npz')
        x=design(X,np.array(['lmp'.index(q) for q in qs]),w['spec'],short)
        pred=x@w['beta']
        z=stats(Y,pred)
        print(name,short,'raw even',Y.mean(1),'est',pred.mean(1),'stats',z,'pass',z[1]<z[3]/2,z[5]<=z[4])
