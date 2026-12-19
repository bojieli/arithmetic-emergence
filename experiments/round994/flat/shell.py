from pathlib import Path
import sys
src=Path('../../round982/stretch/run.py').read_text()
func="""def primitive(t,i):
    q={'weak':'l','mixed':'m','pure':'p'}[tag]
    a=np.load(f'drive_{q}.npz')
    return np.pad(a['h'],(0,len(t)-2429)),np.pad(a['b'],(0,len(t)-2429))
"""
exec(src[:src.index('def primitive')]+func+src[src.index('if __name__'):])
