from pathlib import Path
Path('native.f').write_text(''.join(line+'\n' for line in Path('native.txt').read_text().splitlines() if line.split()[0] in ('fine','rmsfine')))
Path('strict.f').write_text(''.join(Path(f'strict{j}.out').read_text() for j in range(4)))
s=Path('score.py').read_text().replace("name+'.txt'","name+'.f'").replace('==18','==4').replace('scores.csv','strict.csv').replace("'dilation','abelian','generic'","'strict'")
exec(s)
