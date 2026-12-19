# Check replays across worker ranks

For R1730 records on the two common grids, verify each complete raw file against its archived digest before hashing individual contiguous arm histories. Compare control and first two arms against R1676, control and last two arms against R1692 arms zero to two. Use the full 388 columns at every sample. Report mismatches explicitly. R1730 dt=.03125 has no earlier counterpart.
