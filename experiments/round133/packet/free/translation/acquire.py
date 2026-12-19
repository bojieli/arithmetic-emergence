from pathlib import Path
src=Path('../acquire.py').read_text().split("if __name__")[0]
exec(src.replace("Path('free.cu')","Path('read.cu')").replace("Path('schedule.json')","Path('../schedule.json')").replace("c['T']*4*c['n']+1","c['T']+1").replace('r133free','r133read'))
if __name__=='__main__':
    verify()
    for i in [*range(12),12,13,15,22]:
        c=schedule()[i]
        for b in [0,1]:
            if '--bounded' in sys.argv and datetime.datetime.now(datetime.timezone.utc)>datetime.datetime(2026,12,13,22,27,tzinfo=datetime.timezone.utc):sys.exit(0)
            run(c,b)
