"""Non-destructive status from completed cases of one temporary stream."""
from pathlib import Path
from tempfile import TemporaryDirectory
import run
def preview():
    P=next(Path('.').glob('tmp*/samples.txt'),Path('samples.txt'))
    lines=P.read_text().splitlines(True)
    if lines and not lines[-1].endswith('\n'):lines.pop()
    with TemporaryDirectory() as d:
        p=Path(d)/'completed';p.write_text(''.join(lines[:8*(len(lines)//8)]))
        D=run.load(p)
    out=[]
    for axis,mode in dict.fromkeys((k[0],k[3]) for k in D):
        if any(k[0]==axis and k[3]==mode and k[2]!=0 for k in D):
            out.append(run.summarize(D,axis,mode))
    return out
if __name__=='__main__':preview()
