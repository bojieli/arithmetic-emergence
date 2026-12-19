from pathlib import Path
src=Path('../../round515/causal/original.py').read_text().split('def truth')[0].replace('default_rng(515)','default_rng(537)')
exec(src)
np.savez('setup.npz',D=D,b=b,g=g,mixed=initial('mixed'),wave=initial('wave'))
print(D.shape)
