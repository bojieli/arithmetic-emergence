from detector import *
q,label,scale=sys.argv[1:4]
step=float(sys.argv[4]) if len(sys.argv)>4 else .0625
sys.argv=['',q,'loaded',str(step)]
exec(Path('../../round1008/joint/simulate.py').read_text().split('z=np.load')[0])
drive=np.load(label+'.npz')
wave=np.stack([drive['h'],drive['b']])
wave[:,1:]/=2*r[1:]
a=np.load(f'../../round1008/joint/loaded_{q}_{step}.npz')['0.0']
v=[]
for sign in [1,-1]:
    z=f+sign*float(scale)*E*wave[:,None,:]
    out=subprocess.check_output(['./long',str(L),str(h),str(dt),str(T)],input=idx.astype('i').tobytes()+z.tobytes())
    x=np.frombuffer(out,'d').reshape(-1,65)[:,cl]
    assert np.isfinite(x).all()
    v.append(read(q,x,a)*1.e6)
v=np.array(v)
odd=(v[0]-v[1])/(2*float(scale))
print(q,label,scale,step,'raw and corrected +/-',v,'scaled odd',odd,'pred',drive['pred']['lp'.index(q)],flush=True)
np.savetxt(f'{q}_{label}_{scale}_{step}.txt',v)
