from pathlib import Path
src=Path('../../round1003/screen/setup.py').read_text()
old='(450,-2,120),(660,1,120)'
assert old in src
exec(src.replace(old,'(450,-1.974,120),(660,.991,120)').replace('"chi.npy"','"../../round1003/screen/chi.npy"'))
