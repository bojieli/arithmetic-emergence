from pathlib import Path
s=Path('sources.py').read_text()
Path('runner.py').write_text(s[:s.index('sys.path.insert')]+"v=np.load('media.npz')['v'];ids=np.load('media.npz')['ids']\n"+s[s.index('sign='):s.index('if __name__')])
