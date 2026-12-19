from pathlib import Path
def collect(parent,filename):
 lines=[]
 for d in range(3):
  path=Path(parent)/f'axis{d}_extended1.txt'
  for line in path.read_text().splitlines():
   s=line.split()
   if s[2:5]==['0','0','4'] and int(float(s[8]))%2==0:lines.append(' '.join(s[:17]))
 Path(filename).write_text('\n'.join(lines)+'\n')
if __name__=='__main__':
 collect('../../round56/write','reference.txt')
