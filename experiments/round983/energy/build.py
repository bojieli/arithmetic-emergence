from pathlib import Path
src=Path('../../round972/energy')
s=(src/'body.cpp').read_text()
s=s.replace('double D;', 'double D,width,mid,endtime;').replace('375','endtime').replace('300','mid').replace('150.','width').replace('150','width')
s=s.replace(' L=atoi',' width=atof(argv[5]);mid=225+width/2;endtime=225+width;\n L=atoi').replace('n*dt>=445','n*dt>=endtime+70')
Path('body.cpp').write_text(s)
s=(src/'run.py').read_text().replace('T=int(sys.argv[4])','w=int(sys.argv[4]);T=w+550').replace('str(T)]','str(T),str(w)]').replace('T-444','T-w-294').replace("_{T}.npz',h=h","_{w}.npz',w=w,h=h")
Path('run.py').write_text(s)
