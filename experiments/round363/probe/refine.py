from pathlib import Path
exec(Path('distance.py').read_text().replace("f'D{d}_{i}'","f'H{d}_{i}'").replace('X=100,W=144','X=100,W=144,h=.0625'))
