from pathlib import Path
s=Path('compare_selected.py').read_text().replace("chosen_*.npz","quad_*.npz").replace("g_700d100_","g_525d180_").replace("1040_0.016_1620","905_0.016_1350").replace("fn if dt=='0.05' else 'fine/'+fn","'fine/'+fn")
exec(s)
