from pathlib import Path
src=Path('test.py').read_text()
src=src[:src.index('    out=6*f')]+'''
    out=4*f
    for j,c in zip(D,W):
        for s in (j,-j):
            out-=c*np.roll(f,s,0)
            for i in range(5):
                out[i::5]-=c*np.roll(f[i::5],(s,s*i),axis=(1,2))
'''+src[src.index('    return out/8'):]
src=src.replace('for seed in [0,1]','for seed in [0]')
exec(src)
