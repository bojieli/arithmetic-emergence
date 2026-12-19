from pathlib import Path
s=Path('score.py').read_text().replace("exec(Path('original.py').read_text()", """exec(Path('original.py').read_text().replace('c*(r[n][0]-r[q][0])','0.8*c*(r[n][0]-r[q][0]-.5)').replace('c*(r[end][0]-r[q][0])','0.8*c*(r[end][0]-r[q][0]-.5)')""")
exec(s)
