from kernel import *
from scipy.signal import fftconvolve,find_peaks
import csv
def slide(k):
    # Compact s=1 pulse over [0,552], convolve exact kernel pair over launch delays.
    t=np.arange(552*16+1)/16
    F,H=parts(t,1,552).sum(0)
    y=fftconvolve(k.b,F[None,::-1],mode='valid',axes=1)+fftconvolve(k.a,H[None,::-1],mode='valid',axes=1)
    return y[:,:int(1259*16)+1:16]*1e6*E
def plot(paths):
    out=['<svg xmlns="http://www.w3.org/2000/svg" width="940" height="660" viewBox="0 0 940 660"><rect width="940" height="660" fill="#fbfbfa"/><g font-family="Arial" fill="#172736">']
    def label(x,y,t,size=13):
        out.append(f'<text x="{x}" y="{y}" font-size="{size}">{t}</text>')
    label(28,36,'Same spherical pulse, different arrival times',24)
    label(28,61,'Predicted odd age at frames 2096–2176 in microtime. Each panel has its own vertical scale.',14)
    for i,(q,v) in enumerate(paths.items()):
        y=168+i*174
        limit=np.ceil(abs(v).max()/500)*500
        label(20,y+6,{'l':'W','m':'M','p':'P'}[q],20)
        for g in [-1,0,1]:
            Y=y-65*g
            label(54,Y+4,int(g*limit))
            out.append(f'<path d="M110 {Y}H910" stroke="#c8d2d6"/>')
        for j,color in enumerate(['#176da3','#b34f21']):
            d=' '.join('%.2f,%.2f'%(110+800*k/(len(v[j])-1),y-65*t/limit)for k,t in enumerate(v[j]))
            out.append(f'<polyline points="{d}" fill="none" stroke="{color}" stroke-width="1.7"/>')
    for t in (155,400,650,900,1100,1259):
        x=110+800*(t-155)/1104
        label(x-12,606,t)
    label(380,638,'Start of the 552-unit pulse')
    for x,c,name in [(675,'#176da3','Raw'),(771,'#b34f21','Corrected')]:
        out.append(f'<path d="M{x} 32h32" stroke="{c}" stroke-width="3"/>')
        label(x+40,37,name,15)
    Path('delay.svg').write_text(''.join(out+['</g></svg>']))
def main():
    paths={}
    for q in 'lmp':
        k=Kernel(q)
        y=slide(k)[:,155:]
        assert max(abs(y[:,-1]-k.split(1).sum(0)))<1e-4
        paths[q]=y
        for j in (0,1):
            z=y[j]
            print(q,j,'ends',z[0],z[-1],'min max onset',z.min(),z.max(),155+z.argmin(),155+z.argmax(),'zero crossings',sum(z[1:]*z[:-1]<0),'max change per frame',max(abs(np.diff(z))))
    a=np.column_stack([np.arange(155,1260),*map(lambda z:z.T,paths.values())])
    np.savetxt('delay.csv',a,fmt='%.7f',delimiter=',',header='onset,Wraw,Wcorrected,Mraw,Mcorrected,Praw,Pcorrected',comments='')
    plot(paths)
if __name__=='__main__':main()
