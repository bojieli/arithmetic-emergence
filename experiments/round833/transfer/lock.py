from pathlib import Path
s=Path('delay.cpp').read_text()
s=s.replace('void tick(){','void tick(int lock=-1){')
s=s.replace('double lost=0;','''double lost=0;
        int p=(i+L-lock)%L;
        bool left=lock>=0 && p<=5+1;
        bool right=lock>=0 && (p<=5||p==L-1);''')
s=s.replace('double x=a[g]-b[g],y=c[g]-b[g]', 'double x=left?0:a[g]-b[g],y=right?0:c[g]-b[g]')
s=s.replace('    if(!funded){','    // During veto exchange, the six sites are temporarily isolated.\n    for(int t=0;t<10;t++)tick(j);\n    if(!funded){').replace('else for(int t=0;t<10;t++)A.tick();','else {for(int t=0;t<10;t++)A.tick();for(int t=0;t<10;t++)A.tick(j);}')
Path('lock.cpp').write_text(s)
