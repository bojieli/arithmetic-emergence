from pathlib import Path
src=Path('shell.py').read_text()
src=src.replace('exec(src[:src.index(', 'src=src.replace("states_{scale}","control_{scale}")\nexec(src[:src.index(')
exec(src)
