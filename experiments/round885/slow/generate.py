from pathlib import Path
rdir=Path('../../round858/memory')
x=(rdir/'fold.cpp').read_text().replace('"foldbase.cpp"','"../../round858/memory/foldbase.cpp"')
x=x.replace('inline double b(double t)','double stretch;\ninline double b(double t)').replace('step(t-270)-step(t-390)','step((t-270)/stretch)-step((t-270)/stretch-120)').replace('(primitive(t-270)-primitive(t-390))','stretch*(primitive((t-270)/stretch)-primitive((t-270)/stretch-120))').replace('t-r>=450','t-r>=270+180*stretch').replace('L=atoi(argv[1]);','stretch=atof(argv[7]);L=atoi(argv[1]);')
Path('slow.cpp').write_text(x)
