from pathlib import Path
s=Path('quartic.py').read_text()
s=s[:s.index('    values=[]')]+'''    return q,p,modes,pairs,K
'''
Path('coefficients.py').write_text(s)
