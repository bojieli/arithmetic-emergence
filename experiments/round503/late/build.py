from pathlib import Path
s=Path('../../round496/freefall/evolve.cu').read_text()
s=s.replace('int a=k/5,z=k%5;', 'int a=k/5%5,z=k%5,y=k/25;')
s=s.replace('fld((k+5)%25)-fld((k+20)%25)-fld(a*5+(z+a)%5)-fld(a*5+(z+5-a)%5)','fld(y*25+(k+5)%25)-fld(y*25+(k+20)%25)-fld(((y+1)%5)*25+a*5+(z+a)%5)-fld(((y+4)%5)*25+a*5+(z+5-a)%5)')
s=s.replace('25L','125L').replace('8L*25*','8L*125*').replace('nz,25,','nz,125,').replace('256,25)','256,125)')
s=s.replace('if(fread(buf.data(),1,bytes,stdin)!=bytes)return 3;', 'if(fread(buf.data(),1,bytes,stdin)!=bytes)return 3;')
Path('evolve.cu').write_text(s)
