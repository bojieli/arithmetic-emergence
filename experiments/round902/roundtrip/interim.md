# Partial post-transit check

Interim (`interim.log`) reads only complete time frames from live GPU files, discards the last potentially short record, and checks R36 position and phase against the saved launch through 720. It requires the entire nominal slope window to have arrived.

| D | Before return | After return | R911 dipole | Corrected |
|---|---:|---:|---:|---:|
|200|.305|12.668|11.472|1.197|
|240|.358|7.071|7.339|−.268|

All rates in ppm, full one-way M−W minus measured. D200 post window ends at 721.2, so almost all its observations were already known during model development. D240 ends at 833.4 and most of that window is new. D300 remains the cleanest prospective timing check. Neither the three-distance pass nor the alignment comparison is evaluated yet.
