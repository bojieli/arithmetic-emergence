ssh cloudml3 'cd /public-tools/r525; tar cf - data/*.npz' | tar xf -
ssh cloudml3 'cd /public-tools/r525; tar cf - test/*.npz' | tar xf -
