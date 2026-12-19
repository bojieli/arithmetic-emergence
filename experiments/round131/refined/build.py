from pathlib import Path
src=Path('../../round126/lower')
s=(src/'model.cu').read_text()
s=s.replace('K=.20890894205034952,C=12*(1+K)','K0=.20890894205034952,K=K0/(REF*REF),W5=1+K0-K,C=12*(1+K0)')
s=s.replace('-K*s-t;', '-K*s-W5*t;').replace('h<2?K:1.', 'h<2?K:W5').replace('len==4?0.:1.', 'len==4?0.:W5')
s=s.replace('ss*ss*ss*ss*ss:', 'ss*ss*ss*ss*ss/(REF*REF*REF*REF):')
s=s.replace('fabs(next)>1.||fabs(a)>1.||fabs(b)>1.', 'fabs(next)>REF||fabs(a)>REF||fabs(b)>REF')
s=s.replace('42*NC','(40*REF+2)*NC').replace('T+41','T+40*REF+1').replace('k<=41','k<=40*REF+1')
s=s.replace('1,amp,24.,','1,amp,12.*REF,').replace('im0,width,','im0,width*REF,').replace('imag0,width,','imag0,width*REF,')
s=s.replace('r2>75*75','r2>75*75*REF*REF')
Path('model.cu').write_text(s)
s=(src/'launch.sh').read_text()
s=s[:s.index('case "$1"')]+'''case "$1" in full[12]|blend[12]|full[12]large|blend[12]large|off[12]|full1single|blend1single|blend2half) ;;*)exit 1;;esac
'''+s[s.index('options='):]
s=s.replace('-DSEXTIC=$4','-DSEXTIC=1 -DREF=$4')
Path('launch.sh').write_text(s)
