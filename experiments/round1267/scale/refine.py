import os,subprocess,sys,time
gpu,rank=map(int,sys.argv[1:])
os.environ['CUDA_VISIBLE_DEVICES']=str(gpu)
sizes=list(range(5,32,2))+[41,51,101]
tasks=[(n,d) for d in [.0125,.00625,.003125] for n in sizes]
for n,d in tasks[rank::24]:
 tag=f'{n}_100_{d}_1'
 if os.path.exists(tag+'.out'):continue
 print('start',tag,time.time(),flush=True)
 with open(tag+'.part','w') as f:subprocess.run(['./scale',str(n),'100',str(d),'1'],stdout=f,check=True)
 os.rename(tag+'.part',tag+'.out')
 print('done',tag,time.time(),flush=True)
