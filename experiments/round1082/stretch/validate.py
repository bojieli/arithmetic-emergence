"""Local checks including a synthetic duration test with no claim of production results."""
from score import *
import tempfile,os,shutil,snapshot
from contextlib import redirect_stdout
from io import StringIO
def check_fetch():
    # Exercise installation, completion marker and wrong-dt rejection in an isolated temporary folder.
    source=Path('../../round947/reunion/high_m200_.04_960_2').resolve()
    dispatch=Path('dispatch.log').resolve()
    cwd=Path.cwd()
    real=snapshot.ssh
    with tempfile.TemporaryDirectory(dir='.') as tmp:
        try:
            os.chdir(tmp)
            shutil.copyfile(dispatch,'dispatch.log')
            def fixture(host,cmd):
                if cmd.startswith('cat '):
                    return Path(str(source)+Path(cmd.split()[1]).suffix).read_bytes()
                assert cmd.startswith('sha256sum ')
                return ''.join(snapshot.digest(str(source)+Path(f).suffix)+'  '+f+'\n' for f in cmd.split()[1:]).encode()
            snapshot.ssh=fixture
            j=snapshot.manifest()['cloudml3'][-1]
            assert j[-1]=='.01'
            p=snapshot.stem('m','.01','high')
            try:snapshot.install('cloudml3',p,'high',j)
            except (AssertionError,ValueError):pass
            else:raise AssertionError('accepted short transaction')
            assert local('m','.01','high') is None
            # Positive fixture archive at its own length.
            v=snapshot.verify
            try:
                snapshot.verify=lambda src,T:v(src,960)
                snapshot.install('cloudml3',p,'high',j)
                assert local('m','.01','high')==p and local('m','.02','high') is None
                shutil.copytree('dt01','dt02')
                try:local('m','.02','high')
                except AssertionError:pass
                else:raise AssertionError('accepted wrong timestep')
            finally:snapshot.verify=v
        finally:
            snapshot.ssh=real
            os.chdir(cwd)
    print('Archived fixture installed. Wrong duration and misplaced dt marker rejected.')
def synthetic():
    # Same monotone reference and test carrier gives zero age gain. A nonzero launch
    # displacement from the frozen forecast exercises all velocity and action code.
    w=Scaled(2);t=np.arange(1941)
    X=.025*np.cos(.4*t[:,None]-4*np.pi*np.arange(125)[None,:]/5)
    d=np.zeros((1941,3,10));d[:,:,6]=.4*t[:,None]
    r=d[:1921].copy()
    r[:,:,3]=c*np.load(ROOT/'mixed_240_2.npz')['z'][:,5,None]
    z=list(evaluate('m',2,'.01',(X,d),(X[:1921],r)))[0]
    assert abs(z['fixed'])<1e-5 and abs(z['cap']-21893.0919055)<1.e-5
    assert abs(z['second']+z['cap']/2)<1e-5
    for k in ['unit','cost','pathUpper']:assert np.isfinite(z[k])
    assert z['pathBracket']<.001
    print('Synthetic 1920/1940 window and null age passed. This is not a production record.')
def gates():
    # Spot-check the strict inequalities, not just the happy path.
    with redirect_stdout(StringIO()):
        r={k:0. for k in ['fixed','first','unit','joint','cost','pathUpper']}
        m=dict(r,full=101.,second=201.)
        t={('m','.02'):m,('p','.02'):m.copy()}
        assert gate(t)=='PENDING'
        t['m','.01']=m.copy()
        assert gate(t)=='PASS'
        t['m','.01']['second']+=30
        assert gate(t)=='FAIL'
        t['m','.01']['second']-=30
        t['p','.02']['full']=100.
        assert gate(t)=='FAIL'
    print('Protocol gate boundaries passed.')
def check_predictions():
    for s in [1,2]:
        for q in 'lmp':
            p=forecast(q,s)
            lines=(ROOT/'scale.log').read_text().splitlines()
            get=lambda tag:[l for l in lines if l.startswith(f'{tag} {names[q]} {120*s} {s} ')][0]
            high=list(map(float,get('forecast').split()[-11:]))
            split=list(map(float,get('split').split()[-9:]))
            for key,j in [('xmid',0),('xend',1),('overlap',3),('cap',4),('raw',5),('fixed',7),('unit',8)]:
                assert abs(p[key]-high[j])<1e-6
            for key,j in [('first',2),('second',5)]:assert abs(p[key]-split[j])<1e-5
    print('R1080 scale.log and frozen arrays agree for every profile at both durations.')
if __name__=='__main__':
    check_predictions()
    check_fetch()
    synthetic()
    gates()
