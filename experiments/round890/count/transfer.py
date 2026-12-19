from trend import *
def load(tag,q,site,kind):
    folder='863/third' if q=='p' else '865/reverse' if tag=='reverse' else '860/memory'
    a=np.load(f'../../round{folder}/{tag}_{q}200_.04_1080_2.npy')
    return detector(a[:,site],kind)
def main():
    for q,r in [('p','pulse'),('m','reverse')]:
        end=1079 if r=='reverse' else 1080
        try:
            y=ref.age(q,r,end)[1]-ref.age('l',r,end)[1]
            slopes=np.array([ref.rate(y,i,min(i+180,end)) for i in [540,720,900]])
            print(q,r,'R36',slopes)
            for kind in ['charged','oriented']:
                p=np.array([load(tag,k,0,kind) for k in ['l',q] for tag in ['isolated',r]])
                print(kind,'pulse minus isolated',np.min(p[1::2,540:]-p[::2,540:]),np.max(p[1::2,540:]-p[::2,540:]))
                rw=load('isolated','l',0,'charged')[-1]/1080
                for n in [0,1,-3]:
                    z,alarm=analyze(p,n)
                    ix=np.array([720,900,1080])+min(n,0)
                    d=evaluate(ref.t[:end+1],z[:end+1]*1.e6/rw,y)
                    a=np.array([d[k] for k in ['a','b','c']])
                    print(n,'rates',a,'maxerr',max(abs(a-slopes)),'rms',d['rms'],'alarm',alarm[ix]*1.e6)
        except FileNotFoundError as exc:print('unavailable',exc)
if __name__=='__main__':main()
