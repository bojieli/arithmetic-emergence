from pathlib import Path
import sys
src=Path('../../round982/stretch/run.py').read_text()
func="""from design import primitive as base
def primitive(t,i):
    H,F=np.einsum('i,ijk->jk',np.load('weights.npy')[i],base(t,i))
    assert max(abs(H[t>=1790]))<1e-9
    H[t>=1790]=0;F[t>=1790]=0
    return H,F
"""
exec(src[:src.index('def primitive')]+func+src[src.index("if __name__"):])
