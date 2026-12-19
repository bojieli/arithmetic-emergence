# Source mask response depends on two angular components

The original radius-dependent dipole reduces RMS error from 24.43 ppm for complete removal to 20.55 ppm across six M−W rate changes. Predicting zero change gives 20.26 ppm. The original comparison passes but the dipole alone gets the sign wrong at radius 24. Scores (`latest.log`).

R927 predicts a large spherically symmetric response under partial masking of the source core. Add it to the dipole without fitting. R48 and R80 M−W data were known when developing this extension. The R24 sum was recorded before collection, and both components for P−W were saved before reading P results. Changes relative to the unmodified pair are in ppm.

| Mask radius | Window | M−W model | M−W observed | P−W model | P−W observed |
|---|---|---:|---:|---:|---:|
|24|480–720|−15.66|−18.33|−15.97|−18.68|
|24|600–720|−36.08|−42.66|−36.76|−43.41|
|48|480–720|5.32|5.53|5.41|5.61|
|48|600–720|8.43|8.40|8.55|8.47|
|80|480–720|6.99|7.62|7.11|7.74|
|80|600–720|11.32|12.09|11.49|12.23|

R24 passes the secondary sign and 25% magnitude check for both contrasts. The RMS error falls to 2.93 and 2.96 ppm respectively. Joint scores (`joint.log`). The R24 model misses by 15% of measured magnitude. Changing the coupling can alter the dynamics of the source itself. A large response to masking does not establish a large monopole contribution in the original system. R910 will distinguish odd and even parts directly. R929 studies finite amplitude.
