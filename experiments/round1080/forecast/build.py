from pathlib import Path
p=Path('../../round1068/size')
s=(p/'extra.cpp').read_text().replace('double width,','double scale, width,').replace('t-210','t-210*scale').replace('t-420','t-420*scale').replace('240','240*scale')
s=s.replace(' width=atof',' scale=atof(argv[6]);width=atof')
Path('wave.cpp').write_text(s)
s=(p/'check.py').read_text().replace("exec(src.replace('./wave','./extra'))", """scale=int(sys.argv[6])
exec(src.replace('str(width)]','str(width),str(scale)]'))""")
s=s.replace('from predict1068 import predict','from budget import predict').replace('predict(tag+"5",width,','predict(scale,tag,width,')
Path('run.py').write_text(s)
