# Coverage change

The original dispatch and remote PID manifests identified all 13 R1079 jobs, 3 R1078 jobs and 2 R1077 jobs. On 16 December, cloudml4 and cloudml5 were reserved for other work before those assigned jobs finished. The read-only fetcher now polls cloudml2 and cloudml3 only. No GPU was launched for this analysis.

| Round | Interrupted records |
|---|---|
| R1078 | W width 200 dt=.01 |
| R1079 | W M P width 100, P width 140, W width 160, M width 200 dt=.01 |

The [recovery plan](recovery.md) repeats these seven records on cloudml2 and cloudml3, adding M80 at dt=.01. The run scripts, physical input parameters and analysis are unchanged. No files from unfinished runs or substitutes enter the scores. The manifest (`progress.log`) records the originating host and lane for each completed pair.
