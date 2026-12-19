from pathlib import Path
src=Path('../../round911/transfer/scatter.cpp').read_text().split('void evolve')[0]
src=src.replace('void translate','void dip')
s=Path('../../round906/scatter/scatter.cpp').read_text()
src+='void translate'+s.split('void translate')[1].split('void evolve')[0]
src+=Path('body.cpp').read_text()
Path('scatter.cpp').write_text(src)
s=Path('../../round929/nonlinear/recv.py').read_text().split('records=[]')[0].replace('T=800','T=1120').replace('L=int(1180','L=int(1640').replace("['weak',sys.argv[9]]","['weak','mixed']")
s+=Path('readout.py').read_text()
Path('run.py').write_text(s)
