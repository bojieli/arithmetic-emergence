from pathlib import Path
import sys
src=Path('run.py').read_text().replace('t=155+(t-155)/scale','t=155+(t-155-(3-scale)*552)/scale').replace('states_{scale}', 'delayed_{scale}')
exec(src)
