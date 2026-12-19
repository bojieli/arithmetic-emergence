from pathlib import Path
import numpy as np
exec(Path('finite.py').read_text().replace('exec(src.split', '''src=src.replace("I=-.0031655*(front(r-270)-front(r-390))/(2*np.maximum(r,1))","I=sum(-.0031655*w*(front(r-c+30)-front(r-c-90))/(2*np.maximum(r,1)) for w,c in zip(np.loadtxt('weights.txt'),[180,300,510]))")
exec(src.split''').replace("f'{tag}_","f'shape_{tag}_"))
