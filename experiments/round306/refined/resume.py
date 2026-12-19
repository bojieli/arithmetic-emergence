"""Run exactly the frozen R306 command, retaining a small remote record across SSH loss."""
import sys,subprocess,time,runpy,shlex
run=subprocess.run
def remote(argv,*pos,**kw):
 if argv[:3]!=['ssh','-T','cloudml2']:return run(argv,*pos,**kw)
 script=argv[3];inp=kw['input'].decode();log=kw['stderr'];target=kw['stdout']
 idx=target.name.split('.')[0];directory='/tmp/arith306/ramp/'+idx
 setup=f"""set -eu
if mkdir {directory} 2>/dev/null; then
 cd {directory}
 cat >launch.sh <<'SCRIPT'
{script}
SCRIPT
 cat >input <<'ARGS'
{inp}
ARGS
 nohup sh -c 'sh launch.sh <input >raw 2>log && mv raw done || touch error' </dev/null >/dev/null 2>&1 &
fi
cd {directory}
for t in $(seq 1 30);do
 if test -e done;then cat done; exit 0;fi
 if test -e error;then cat log >&2;exit 1;fi
 sleep 2
done
exit 90
"""
 while time.time()<1797229500:
  r=run(argv[:3]+[setup],stdout=subprocess.PIPE,stderr=log)
  if r.returncode==0:
   target.write(r.stdout);target.flush()
   return
  if r.returncode not in (90,255):raise RuntimeError(idx,r.returncode)
  if r.returncode==255:time.sleep(15)
 raise TimeoutError(idx)
subprocess.run=remote
runpy.run_path('launch.py',run_name='__main__')
