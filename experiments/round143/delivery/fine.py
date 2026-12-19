from pathlib import Path
s=Path('score.py').read_text()
s=s.replace("[1.,.6,1.6]","[.5,.3,.8]").replace("exec(Path('original.py').read_text()", """exec(Path('original.py').read_text().replace('radius+.1','radius+.05').replace('>=.125','>=.0625')""")
exec(s)
