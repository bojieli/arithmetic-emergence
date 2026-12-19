#!/usr/bin/env python3
# usage: queue.py GPU jobsfile ; each line: name args...   (skips jobs whose .done marker exists). Runs sequentially.
import sys, os, subprocess
gpu, jf = sys.argv[1], sys.argv[2]
os.makedirs('runs', exist_ok=True)
env = dict(os.environ, CUDA_VISIBLE_DEVICES=gpu, PYTHONPATH=os.path.abspath('py'), R410PY=os.path.abspath('py'))
for line in open(jf):
    line = line.split('#')[0].strip()
    if not line: continue
    name, *args = line.split()
    if os.path.exists('runs/%s.done' % name): continue
    with open('runs/%s.log' % name, 'w') as lg:
        rc = subprocess.call(['python3', 'form.py', '--out', 'runs/' + name] + args, stdout=lg, stderr=subprocess.STDOUT, env=env)
    if rc == 0: open('runs/%s.done' % name, 'w').write('ok')
