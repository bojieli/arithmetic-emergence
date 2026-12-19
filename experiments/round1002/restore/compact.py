from pathlib import Path
for q in 'lmp':
    for hold in ['loaded','stripped']:
        for dt in ['0.04','0.0625']:
            if hold!='loaded' or dt!='0.0625':
                Path(f'{hold}_{q}_{dt}.npz').unlink(missing_ok=True)
        for delay in [0,551,1104]:
            Path(f'shift_{hold}_{q}_{delay}.npy').unlink(missing_ok=True)
    for prefix in ['variation','obs']:
        Path(f'{prefix}_{q}.npy').unlink(missing_ok=True)
Path('tail_p_0.0625.npz').unlink(missing_ok=True)
