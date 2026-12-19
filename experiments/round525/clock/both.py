from pathlib import Path
src=Path('disorder.py').read_text()
src=src.replace("if tag=='low':q=q@V@V.T","if tag=='high':q-=q@V@V.T")
src=src[:src.index('    jobs=[')]+"""    jobs=[('high',k) for k in [101,102,103]]
"""+src[src.index('    active=[]'):]
src=src.replace("path='data/'","path='test/'").replace("Path('data')","Path('test')")
src=src.replace('high','both').replace('np.abs(mu-.41562693777745**2)<1.e-9','mu<.416**2')
exec(src)
