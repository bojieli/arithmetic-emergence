from read import *
def infer(y,k):
    f=local(y,True)
    i=np.argmax(abs(f))
    if i<5 or i+5>=len(f):return np.array([np.nan]*3)
    omega=np.polyfit(dt*np.arange(-5,6),np.unwrap(np.angle(f[i-5:i+6])),1)[0]
    if omega<=mass[k]:return np.array([omega,np.nan,np.nan])
    return np.array([omega,mass[k]/omega,c*np.sqrt(1-(mass[k]/omega)**2)])
def run():
    base=np.genfromtxt('scores.csv',names=True,dtype=None,encoding='utf8',delimiter=',')
    with open('single.csv','w') as file:
        w=csv.writer(file)
        w.writerow('m k h dt_h winding frequency ratio v dv_vs_centroid dratio_vs_centroid df dv_bias_corrected dratio_bias_corrected'.split())
        for path in sorted(Path('../../round729/matched').glob('data[0-3]/*.dat')):
            m,k,h,kap,width,a=map(float,path.stem.split('_'))
            if not kap:continue
            y=np.fromfile(path,np.complex128).reshape(81,n)[:,149]
            est=infer(y,k);model=infer(packet(k,kap,width)[:,149],k)
            r=round(kap/mass[k],3)
            row=base[(base['medium']==m)&(base['k']==k)&(base['h']==h)&(base['dt_h']==a)&(base['winding']==r)&(base['mode']=='centroid')][0]
            out=est[2]-row['speed'];rat=est[1]-row['rest_ratio']
            w.writerow([m,k,h,a,r,*est,out,rat,est[0]-model[0],out-(model[2]-row['finite_speed']),rat-(model[1]-row['finite_ratio'])])
    d=np.genfromtxt('single.csv',delimiter=',',names=True)
    for m,h in [(0,.016),(0,.008),(0,.004),(1,.008),(2,.004)]:
        b=d[(d['m']==m)&(d['h']==h)]
        print(m,h,len(b),sum(np.isfinite(b['v'])),*[f'{k}={np.nanmax(abs(b[k])):.7f}' for k in b.dtype.names[-5:]])
if __name__=='__main__':run()
