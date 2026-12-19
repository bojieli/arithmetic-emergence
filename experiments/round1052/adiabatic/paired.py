from predict import *
def forecast(q,w,norm=False):
    n=12800 if w<=2880 else 25600
    eta=.00065 if n==12800 else .000325
    d=np.load(f'norm_{q}_{n}.npz' if norm else f'freq_{q}_{n}_{eta}.npz')
    return evaluate(w,d)
def measured(q,w):
    key=dict(W='l',M='m',P='p').get(q,q)
    a,b=[np.load(f'../../round1047/longer/{key}_{w}_{s}.npz')['e']*1e6 for s in [1,-1]]
    i=1820-w//2-380
    return ((a-b)/2)[i:],((a+b)/2)[i:]
def show(q,w,norm):
    pred=forecast(q,w,norm)
    print('case',q,w,'nominal',summary(w,pred).round(3))
    if w>2880:return
    odd,even=measured(q,w)
    print('odd',summary(w,odd).round(3))
    print('even',summary(w,even).round(3))
    miss=summary(w,odd[:len(pred)]-pred[:len(odd)])
    print('diff',miss.round(3))
if __name__=='__main__':
    for q in ['W','M','P','414']:
        for w in (1440,2880,5760,11520):show(q,w,len(sys.argv)>1)
