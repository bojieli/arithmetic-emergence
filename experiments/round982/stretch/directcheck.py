from pathlib import Path
src=Path('dense.py').read_text().split('if __name__')[0]
src=src.replace('ref=f(ta)','''ref=np.load(f'direct_3_{V.tags[q]}_1.0_0.04.npz')['0.0']
    print('maximum difference to original grid',q,np.max(abs(rest-ref[::5])))
    assert np.max(abs(rest-ref[::5]))<1e-8
    # Synthetic playback uses a separately evaluated interpolant of high-rate observed frames.
    f=make_interp_spline(ta,ref,k=7)''')
exec(src)
for q in 'lmp':check(q,5)
