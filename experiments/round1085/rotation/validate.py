"""No SSH. Replay remote compact export and local scoring in a scratch directory."""
import tempfile,os,subprocess,sys
from pathlib import Path
from unittest.mock import patch
import numpy as np
import snapshot
import runpy, types
score=types.SimpleNamespace(**runpy.run_path("score.py"))
print("Archived validation only. A and B below are unrotated R1014 and R985 controls.")
root=Path.cwd()
def mock(args):
    assert args[:4]==['mier-connect','ssh','cloudml2','--']
    prefix,cmd=args[4].split(' && ',1)
    assert prefix in ('cd /public-tools/r1085A','cd /public-tools/r1085B')
    site=prefix[-1]
    src=Path('source'+site)
    cmd=cmd.replace('python3 -B',sys.executable+' -B')
    return subprocess.run(cmd,cwd=src,shell=True,capture_output=True,check=True).stdout
with tempfile.TemporaryDirectory() as tmp:
    try:
        os.chdir(tmp)
        for name in ['init.py','siteA.py','walk.npz','walkA.npz','reduce.py','move.cu']:
            Path(name).symlink_to(root/name)
        for site,folder in score.original.items():
            folder=(root/folder).resolve()
            src=Path('source'+site)
            src.mkdir()
            for name in ['init.py','walk.npz','reduce.py','move.cu']:
                file={'init.py':'siteA.py','walk.npz':'walkA.npz'}.get(name,name) if site=='A' else name
                (src/name).symlink_to(root/file)
            for f in folder.glob('*_p200_.02_720_2.*'):
                if f.suffix in ['.txt','.npy']:(src/f.name).symlink_to(f)
            with patch('snapshot.subprocess.check_output',mock):
                snapshot.collect(site)
            x=score.measure(folder,'.02')
            y=score.measure(site,'.02')
            for key in x:np.testing.assert_array_equal(x[key],y[key])
            print(site,'compact snapshot agrees with full archived volumes at all three apertures')
    finally:os.chdir(root)
score.main(True)
