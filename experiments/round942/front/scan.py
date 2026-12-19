from sample import *
def det(a,x):
    # recurrence of accumulated Gram on current transfer state by adding kinetic and elastic squares
    z=np.zeros((a.shape[1],len(x)))
    y=np.zeros_like(z)
    v=np.zeros_like(z)
    d=np.zeros_like(z)
    for r in (1/a)[::-1]:
        y+=2*r[:,None]*x*v+(r[:,None]*x)**2*z
        v+=r[:,None]*x*z
        d+=r[:,None]*z
        y+=r[:,None]
        z+=x*x*y-2*x*v
        v-=x*y
        d+=y
        z+=1
    return np.sqrt(d)/len(a)
if __name__=='__main__':
 for a in [tour,pal()]:
    x=np.linspace(0,.1,201)
    p=1/det(a,x)
    print(len(a),p.max(),p.max(0)[::10])
    q=[]
    for j in np.linspace(0,len(a),20,endpoint=False,dtype=int):
        q.append(1/det(np.roll(a,j,axis=0),x))
    q=np.stack(q)
    print('best by shift',q.min(0).max(),q.min(0).max(0)[::10],q.max(2).min(0).max())
