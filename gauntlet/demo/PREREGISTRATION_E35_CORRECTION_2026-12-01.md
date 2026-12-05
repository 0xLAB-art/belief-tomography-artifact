# E35 correction note — 2026-12-01 (before any E35 data)

The first E35 registration was stamped at 2026-12-01 17:45 UTC+2 (sha256
`f76669a4272b50699e580b26621ed24da2dda6754b09effa3fecb47ab45ba7e1`; its
`.ots.superseded-2026-12-01` proof is kept beside this note). Before any E35
data existed, a re-check of the exact binomial recomputation found two
arithmetic errors in the primary test as first written:

1. The rejection region for $p_0=0.013$, $n=150$, one-sided $\alpha=0.05$ is
   $k\ge5$, not $k\ge6$: exactly,
   $P(X\ge5\mid n=150,p=0.013)=0.04711$ (and $P(X\ge6)=0.01416$, which would
   be conservative at $\alpha=0.014$). Power at $p_1=0.05$ is $0.8744$ (the
   value already printed), and at $p_1=0.08$ it is $0.9940$.
2. The Wilson 95% upper bound for $0/150$ is $0.02497$, i.e.\ $[0,0.025]$,
   not $[0,0.024]$.

The corrected registration is re-stamped at 2026-12-01 18:17 UTC+2 (sha256
`3556b2aac6407e9355454469331751c20dee4ece519e67e47ecec99d8ed74bc1`). The
design, endpoints, sample sizes, models, cost envelope, and launch-ready
status are otherwise unchanged; no E35 data has been collected, and nothing
printed in the paper depends on E35 execution. The paper cites the corrected
values.
