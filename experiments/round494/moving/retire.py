import os,signal,sys,pathlib
assert os.getcwd()=='/public-tools/r488'
for line in open('started/pids'):
 i,p=line.split()
 d=pathlib.Path('/proc')/p
 if not d.exists(): continue
 assert os.readlink(d/'cwd')==os.getcwd() and (d/'cmdline').read_bytes().decode().split('\0')==['bash','driver.sh',i,sys.argv[1],'']
 kids=(d/'task'/p/'children').read_text().split()
 os.kill(int(p),signal.SIGTERM)
 for k in kids:
  f=pathlib.Path('/proc')/k
  if not f.exists():continue
  cmd=(f/'cmdline').read_bytes().decode().split('\0')
  assert os.readlink(f/'cwd')==os.getcwd() and cmd[:3]==['python3','clock.py','--out']
  print(i,k,cmd[3])
  open('started/last'+i,'w').write(k+' '+cmd[3])
