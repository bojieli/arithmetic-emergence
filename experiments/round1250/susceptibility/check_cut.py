from pathlib import Path
exec(Path('validate_late.py').read_text().replace("f'g_", "f'c_").replace("'latecheck'","'cutcheck'"))
exec(Path('cancellation.py').read_text().replace("'g_","'c_").replace("'cancel'","'cutcancel'"))
