from pathlib import Path
s=Path('score.py').read_text().replace('from shell import *','from refine import *').replace('a,j=560,920','a,j=2240,3680').replace("len(rows)==18","len(rows)==6").replace("'scores.csv'","'fine.csv'")
exec(s)
