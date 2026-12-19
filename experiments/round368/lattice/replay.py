from batch import *
# Run completed cases, optionally restricted to named stems.
os.environ['ALLOW_REPLAY']='1'
os.environ['CUDA_VISIBLE_DEVICES']=os.environ.get('REPLAY_GPU','0')
jobs=[]
for path in sorted(Path('.').glob('*.json')):
 cfg=json.loads(path.read_text())
 if 'args' not in cfg:continue
 if sys.argv[1:] and path.stem not in sys.argv[1:]:continue
 N,R,dt,T,samp,bc,lin,amp,seed,damp,width=cfg['args']
 assert samp==(2 if R<=24 else 4)
 jobs.append(job(path.stem,R,N,T,dt,bc,lin,amp,seed,damp,width,cfg['exe']))
assert jobs
run(jobs)
