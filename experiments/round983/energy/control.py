from pathlib import Path
s=Path('body.cpp').read_text().replace('double D,width','double starttime,savetime,D,width').replace('225','starttime').replace(' width=atof',' starttime=atof(argv[6]);savetime=895; width=atof').replace('n*dt>=endtime+70','n*dt>=savetime')
Path('ctrl.cpp').write_text(s)
s=Path('run.py').read_text().replace('T=w+550','T=1150;name=sys.argv[5];start=825-w if name=="delay" else 225').replace("'./body'","'./ctrl'").replace('str(w)]','str(w),str(start)]').replace('T-w-294','256').replace('{tag}_{h}_{dt}_{w}', '{name}{tag}_{w}')
Path('ctrl.py').write_text(s)
