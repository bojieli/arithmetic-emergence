from pathlib import Path
import run,tempfile
def partial():
    f=next(Path('.').glob('tmp*/samples.txt'),Path('samples.txt'));L=f.read_text().splitlines(True)
    if L and not L[-1].endswith('\n'):L.pop()
    with tempfile.TemporaryDirectory() as d:
        q=Path(d)/'q';q.write_text(''.join(L[:len(L)//8*8]));return run.load(q)
if __name__=='__main__':
    import geometry
    geometry.analyze(partial())
