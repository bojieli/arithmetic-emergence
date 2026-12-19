from pathlib import Path
source=Path('../../round996/neutral/setup.py').read_text().replace("'985':(70000,'finewalk',50)","'1014':(229500,'location',50)")
exec(source)
