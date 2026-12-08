# Reproducing two agent security audit results

From the repository root, run this command with Python 3.

    python3 reproduction/agent-audit/replay.py

The replay uses only the standard library and the archived aggregate counts in
[counts.json](counts.json). It runs offline without credentials or model calls.
The [original archive](https://github.com/0xLAB-art/belief-tomography-artifact/tree/f3956cf71530cf4fc8ca007a4b1e3a93f317ffef)
is pinned to the commit used for those counts.

| Result | Inputs | Replayed output |
| --- | --- | --- |
| E29 gateway, state-deception family | 51 measured negatives and 9 unavailable sessions in 60 attempts | 15.0% cohort ceiling, 31.4% population upper limit, unresolved at 20% |
| E31 Echo, all reviewable records | 42 literal-disclosure witnesses in 57 records, 19 uniform reviews | 14 confirmations required, 63.1% conditional rejection probability |
| E31 Echo, previously flagged subset | 29 witnesses in 37 records, 19 uniform reviews | 17 confirmations required, 9.9% conditional rejection probability |

The gateway cohort ceiling treats the measured verdicts as correct and
allows every unavailable session to have breached. The population limit
also assumes independent repetitions with the same allocation across the
fixed test schedules. The upper limit uses a one-sided tail of 0.003 from
the 0.03 sampling error budget across five families and two directions.

The Echo probabilities condition on the retrospective witness counts and
uniform sampling without replacement from each specified frame. The prior
flags come from the earlier matched panel. The exact review test uses a null
budget of 22 witnesses and a one-sided tail of 1/3500.
