from shared import *
g=int(sys.argv[1]);assert g in (2,3)
task=[0,1]if g==2 else [2,3]
j0,j1=[list(z307)[i]for i in task]
a=prior/j0
deadline=time.time()+900
while not a.with_suffix('.bin').exists():
    if time.time()>deadline:raise RuntimeError('No completed transfer')
    if a.with_suffix('.tmp').exists()and 'Traceback' in (prior/f'g{g}.log').read_text():
        tmp=a.with_suffix('.tmp')
        c=z307[j0]
        print('recover',j0,origin(c,str(a),data.decode_file(tmp,c['h'])),flush=True)
        tmp.rename(a.with_suffix('.bin'))
        work=a.with_suffix('.part')
        with work.open('rb')as f:
            mark,d,b=f.readline().split()
            assert mark==b'RECORDS' and f.read(int(d))==a.with_suffix('.txt').read_bytes() and f.read()==a.with_suffix('.bin').read_bytes()
        work.unlink()
        runner(g)(str(prior/j1),z307[j1]);break
    time.sleep(3)
