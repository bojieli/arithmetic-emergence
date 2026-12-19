from launch import *
import subprocess,sys
a=complex(sys.argv[1])
receiver('b')
import widegrid as wide
wide.X=single.X;wide.P=single.P;wide.B=single.B;extended=wide
Q=charge('a')
def mirror(r,D,Qsum,M):
    def path(*args):
        q=Q+single.B/4
        sol=solve_ivp(lambda t,y:(y[1],-q/y[0]**2),(0,1100),[D,0],rtol=1e-12,atol=1e-13,dense_output=True)
        y=sol.sol(np.arange(1101)).T
        y[:,0]+=D
        return CubicSpline(np.arange(1101),y)
    extended.orbit=path
    return extended.force(r,2*D,single.B,M)+np.stack([np.broadcast_to(-Q*(np.minimum(r,D)/np.maximum(r,D))**l/np.maximum(r,D)+(Q/D if l==0 else 0),(1101,len(r))) for l in range(M)],axis=-1)
cmd=subprocess.check_output
def wrap(argv,input):
    view=np.frombuffer(input,dtype=float,offset=17*9*2*8,count=2*812*25).copy().reshape(2,812,5,5)
    q=np.exp(2j*np.pi*np.arange(5)/5)
    view+=.4*((a-1)*(view@q)[...,None]*q.conj()).real*np.sin(.5*np.pi*np.clip((np.arange(812)*2-100)/60,0,1))[None,:,None,None]**2
    input=input[:17*9*2*8]+view.tobytes()+input[17*9*2*8+view.nbytes:]
    raw=cmd(['./wideemit']+argv[1:],input=input)
    y=np.frombuffer(raw,dtype='f').reshape(1101,221,9,5,5)
    np.save(f'emit_{sys.argv[1]}.npy',y)
    return np.array([],dtype=float).tobytes()
subprocess.check_output=wrap
forceorig=extended.force
def double(r,D,q,M):
    extended.force=forceorig
    return mirror(r,D,q,M)
extended.force=double
extended.sim(280,Q+single.B/2,9,2,.05)
