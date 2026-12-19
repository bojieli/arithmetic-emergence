from pathlib import Path
s=Path('scan.cpp').read_text()
s=s.replace('A[a]=F[a]*(2+F[a]);','''if(argc>5){
      double r=hypot((j-m)*h-offset+z,l*dr),q=r/(.02*c),y=q-int(q);
      double b0=clamp((96-r)/16.,0.,1.),win=b0*b0*b0*(10+b0*(-15+6*b0));
      auto p=&u[int(q)*N+k];
      F[a]=win*((1-y)*p[0]+y*p[N]);p+=20001*N;
      ft[a]=win*((1-y)*p[0]+y*p[N]);
    }
    A[a]=F[a]*(2+F[a]);''')
Path('variant.cpp').write_text(s)
s=Path('loaded.py').read_text()
s=s.replace("str(x)]","str(x)]+extra").replace("'./scan'","'./variant'").replace("f'loaded_{tag}_{n}.npy'","f'{mode}_{tag}_{n}.npy'").replace('n=int(sys.argv[1])','n=int(sys.argv[1]);mode=sys.argv[2];extra=[] if mode=="restored" else ["coord"]')
Path('variant.py').write_text(s)
