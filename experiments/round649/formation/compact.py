from corrected import corrected
from modes import compare
from score import *
def compress(f):
    d=np.load(f)
    h=int(d['h'])
    a=d['a']
    t=d['y'][::100,0]
    ang,rad,plus,content,ov=diagnostics(a,h)
    q=np.column_stack((t,ang,rad,plus,content,ov))
    new=f.with_suffix('.partial.npz')
    np.savez_compressed(new,corr=corrected(a,h),modes=compare(a,h),q=q,examples=a[::50],y=d['y'],h=h,dt=d['dt'],job=d['job'])
    d.close()
    new.replace(f)
if __name__=='__main__':
    for f in sorted(Path('data').glob('*.npz')):
        if 'q' not in np.load(f):compress(f)
