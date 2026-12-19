from pathlib import Path
p=Path('packet.cu').read_text()
p=p.replace('struct Config{','__constant__ double radius;\nstruct Config{')
p=p.replace('S=U+D/C0,v=0;','S=U+D/C0,v=0;\n double b=1./sqrt(1.+(S/radius)*(S/radius));S*=b;')
p=p.replace('M[j]=.2*v;','M[j]=.2*v*b*b*b;')
p=p.replace('row.f[3]=S*S;','double b=1./sqrt(1.+(S/radius)*(S/radius));row.f[3]=row.f[2]*b*b*b;')
p=p.replace('int id;double gam;', 'int id;double gam,Rmax;').replace('cin>>id>>gam>>','cin>>id>>gam>>Rmax>>')
p=p.replace('  vacuum<<<1,1>>>','  OK(cudaMemcpyToSymbol(radius,&Rmax,sizeof(double)));\n  vacuum<<<1,1>>>')
Path('saturated.cu').write_text(p)
s=Path('launch_template.py').read_text().split('def jobs():')[0]
s=s.replace('packet.cu','saturated.cu').replace("row,c['gamma'],c['m']","row,c['gamma'],c['radius'],c['m']").replace('packet110','saturated113')
s=s.replace("if Path(name+'.txt').exists():","if Path(name+'.txt').exists() or Path(name+'.part').exists():")
s=s.replace('if t%64==0 or float(x[-3])>1.e6','if t%128==0 or x[0]==\'failed\' or float(x[-3])>1.e6')
s+='''def jobs(phase):
    m,n,steps,widths=[(120,240,1600,[9.5]),(320,640,1600,[9.5,6,12]),(500,1000,7232,[9.5]),(540,1360,1600,[9.5])][phase]
    rows={}
    for w in widths:
      for sign in (1,-1,0):
        c=config(0,.001*sign,0,steps)
        c.update(radius=1,m=m,n=n,width=w)
        rows[f's{m}_{int(10*w)}_{sign}']=c
    return rows
if __name__=='__main__':
    subprocess.run(['shasum','-a','256','-c','protocol.sha256'],check=True)
    for phase in map(int,sys.argv[1:]):launch(jobs(phase))
'''
Path('gpu.py').write_text(s)
