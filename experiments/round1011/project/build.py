from pathlib import Path
src=Path('../../round1003/screen/init.py').read_text()
assert src.count('        assert screened.shape==chi.shape')==1
src=src.replace('        assert screened.shape==chi.shape','        assert screened.shape==chi.shape\n        screened-=screened.mean(axis=1,keepdims=True)')
Path('init.py').write_text(src)
