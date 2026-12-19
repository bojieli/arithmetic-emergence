# Diagnostic: a shared second launch sample establishes the same pair of axes.
import validation as val
old=val.collect
def anchored(ids,method,site):
    if method=='oriented' and ids[1]>1:
        q=old(val.np.insert(ids,1,1),method,site)
        return val.np.delete(q,1,axis=-1)
    return old(ids,method,site)
val.collect=anchored
val.store=lambda file,rows:__import__('count').store('orientation'+str(seed)+'.csv',rows)
for seed in [915,916]:
    print('seed',seed)
    val.main(seed)
