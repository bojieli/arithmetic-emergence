from pathlib import Path
exec(Path('distance_score.py').read_text().replace("f'D{d}_","f'H{d}_"))
