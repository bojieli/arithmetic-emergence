exec(open('simulate.py').read().split('def pulse')[0])
d=subprocess.check_output(['../../round1002/restore/long',str(L),str(h),str(dt),str(T+16)],input=idx.astype('i').tobytes()+f.tobytes())
a=np.frombuffer(d,'d').reshape(-1,65)[:,cl]
assert np.array_equal(a[:T+1],np.load(f'../../round1002/restore/loaded_{q}_0.0625.npz')['0.0'])
np.save('extra_'+q+'.npy',a[T+1:])
