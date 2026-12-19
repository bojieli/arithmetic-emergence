import contextlib,os,tempfile
from score import *
from sensitivity import sensitivity
root=Path.cwd()
with tempfile.TemporaryDirectory() as folder:
    os.chdir(folder)
    try:
        for line in (root/'predictions.sha256').read_text().splitlines():
            path=line.split()[1]
            Path(path).symlink_to(root/path)
        Path('predictions.sha256').symlink_to(root/'predictions.sha256')
        rows=list(csv.DictReader(open('prediction.csv')))
        # Synthetic ordered endpoints for software verification only.
        d=np.zeros((20001,11));d[:,0]=np.arange(len(d))*500
        for k,r in enumerate(rows):
            d[:,5:8]=np.array([.8,1.,1.01])*(1+.0001*k)
            d[1000:,5:8]*=1-.02*k
            np.savetxt(r['case']+'_1e-05_.05.txt',d,fmt='%.7g')
        with open('rehearsal.txt','w') as f,contextlib.redirect_stdout(f):
            evaluate();sensitivity()
        text=Path('rehearsal.txt').read_text()
        assert 'Primary passed True' in text and 'rank_quartic 1 1 ' in text and 'leave-one-out retention range' in text
        print('Synthetic full-trace rehearsal passed for 16 ordered inputs.')
    finally: os.chdir(root)
