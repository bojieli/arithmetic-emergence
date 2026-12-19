from paired import *
from scipy.optimize import brentq
def ticks(file,speed=1.,warp=False):
    left=np.load(file);right=np.load(str(file)[:-5]+'1.npz')
    t=np.arange(len(left['x']))
    coord=t+.15*t[-1]/(2*np.pi)*np.sin(2*np.pi*t/t[-1]) if warp else t
    L,R=[CubicSpline(coord,z['x']) for z in (left,right)]
    f,g=[CubicSpline(coord,(z['phi']-z['phi'][0])/(2*np.pi)) for z in (left,right)]
    T=coord[-1]
    data=[]
    for n in range(1,int(f(T))):
        a=brentq(lambda s:f(s)-n,0,T)
        arrival=lambda s:s-a-(R(s)-L(a))/speed
        if arrival(T)<0:break
        b=brentq(arrival,a,T)
        echo=lambda s:s-b-(R(b)-L(s))/speed
        if echo(T)<0:break
        c=brentq(echo,b,T)
        data.append((a,b,c,n,g(b),f(c),f(b)))
    return np.array(data)
def obs(data):
    sent,B,returned=data.T
    def change(y):return y[-1]-y[-13]
    return np.array([change(B)/change(v) for v in ((sent+returned)/2,sent,returned)])
if __name__=='__main__':
 with open('radar.csv','w') as f:
    writer=csv.writer(f)
    writer.writerow('D speed wrongWarp emittedFirst emittedLast ratio simultaneous radar_bias_ppm emit_bias_ppm return_bias_ppm quantized_error_ppm'.split())
    for D in (220,260):
        file=root/f'ab_{D}_0_pair_2_0.05_1100_0.npz'
        for speed,warp in [(1.,False),(.85,False),(1.,True)]:
            a=ticks(file,speed,warp)
            vals=a[:,3:6]
            ratio=obs(vals)
            q=obs(np.round(vals*4096)/4096)
            # Passive relabeling is irrelevant once coincidences and phases are recorded.
            sim=(a[-1,4]-a[-13,4])/(a[-1,6]-a[-13,6])
            fields=[D,speed,warp,a[-13,3],a[-1,3],ratio[0],sim,*((ratio/sim-1)*1e6),(q[0]/ratio[0]-1)*1e6]
            print(*fields)
            writer.writerow(fields)
            if speed==1 and not warp:np.savetxt(f'triples{D}.csv',vals,delimiter=',',header='A_send,B_receive,A_return')
