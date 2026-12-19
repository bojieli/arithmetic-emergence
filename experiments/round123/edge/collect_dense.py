from acquire import *
def collect():
    verify()
    for line in Path('dense.sha256').read_text().splitlines():
        h,k=line.split()
        assert hashlib.sha256(Path(k).read_bytes()).hexdigest()==h
    go=runner('dense')
    for i,j in [(1,2),(4,5)]:
        for b in [0,1]:
            for ci in [i,j]:
                c=settings()[ci]
                for d in triplets(c)[b]:
                    if '--bounded' in sys.argv and datetime.datetime.now(datetime.timezone.utc)>=datetime.datetime(2026,12,13,20,53,30,tzinfo=datetime.timezone.utc):return
                    go(dict(d,i=d['i']+500))
                    print(d['i']+500,flush=True)
if __name__=='__main__':collect()
