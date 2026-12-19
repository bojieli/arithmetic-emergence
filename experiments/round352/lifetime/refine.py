from pathlib import Path
s=Path('correct.py').read_text().replace('1.082602301510324','1.083027982351206').replace('.0331050490833581','.03309175252952664').replace('480,.25','480,.125').replace('5200,.25,4800','2800,.125,2400').replace('(.005,0)','(0.,1)').replace("f'Q{a}","f'F{a}")
exec(s)
