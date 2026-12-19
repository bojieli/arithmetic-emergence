from pathlib import Path
s=Path('../../round468/native3d/native.py').read_text()
s=s.replace('a = ap.parse_args()',"""ap.add_argument('--exterior',choices=['center','mean','cut'],required=True)
a = ap.parse_args()""")
s=s.replace('        del r,w', '''        del r,w
        if a.exterior!='cut':
            center=(N//2,)*3
            den=K2e.copy()
            den[0,0,0]=1.
            for it in range(4):
                acc=cp.zeros_like(X)
                kick_k(grd,blk,(X,acc,np.int32(N),np.float64(1.),np.float64(wl),np.int32(rev),np.int32(0)))
                g=acc.mean(0)
                del acc
                ak=cp.fft.fftn(g)
                ak[0,0,0]=0
                delta=cp.fft.ifftn(ak/den).real
                if a.exterior=='center':
                    delta-=delta[center]
                print("exterior",it,float(g.std()),float(delta[center]),float(delta.mean()),flush=True)
                X+=delta[None]
            del den,delta,ak''')
assert 'exterior' in s
Path('periodic.py').write_text(s)
