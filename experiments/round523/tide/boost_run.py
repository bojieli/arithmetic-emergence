from boost import *
for D,tag in [(300,'a'),(300,'d'),(220,'c'),(220,'a')]:
    if not Path(f'axis_{tag}_{D}_9_2_0.05.npz').exists():run(D,tag,9)
    predict(D,tag)
