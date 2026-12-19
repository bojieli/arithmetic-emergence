import tarfile
from statistics import mean
with tarfile.open('../../round444/radiation/data/late.tar.gz') as archive:
    for m in archive:
        data=[list(map(float,l.split())) for l in list(archive.extractfile(m))[1:]]
        assert data[-1][0]==100000
        E0=data[0][4]
        late=[r for r in data if r[0]>=80000]
        print(m.name,'final fifth E25/E0 min mean max, E100/E0 mean, flux t1000..100000, max balance residual',*[round(v/E0,6) for v in (min(r[1] for r in late),mean(r[1] for r in late),max(r[1] for r in late),mean(r[3] for r in late),data[-1][6]-next(r[6] for r in data if r[0]==1000),max(abs(r[4]+r[7]-E0) for r in data))])
