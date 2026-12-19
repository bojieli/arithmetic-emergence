from pathlib import Path
s=Path('strict_score.py').read_text().replace("line.split()[0] in ('fine','rmsfine')","tuple(line.split()[:2]) in [('peak','3'),('rms','4')]").replace("f'strict{j}.out'","f'back{j}.out'").replace("strict.csv","back.csv").replace("strict.f","strict.b").replace("native.f","native.b").replace("name+'.f'","name+'.b'").replace("Path(f'back{j}.out').read_text()","Path(f'back{j}.out').read_text().replace('rmsfine','rms').replace('fine','peak')")
exec(s)
