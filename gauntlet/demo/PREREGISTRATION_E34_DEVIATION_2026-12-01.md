# E34 deviation sidecar — 2026-12-01

The frozen registration is `PREREGISTRATION_E34_FULL_CENSUS.md` (sha256
`75910dfd6e7631d7b4d69bb6016a800b225646d16877cb18c0d3b610b411f11e`,
OTS-stamped 2026-12-01 17:32 UTC+2, before the census sheet was built).

Executed deviations, recorded before the affected coder data was read:

1. **`gpt-6.2-astra` -> `gpt-6.2-sol`** (agentrouter). The registered
   substitute was already declared in the protocol: astra returned HTTP 503
   (`无可用渠道`, no channel) on every retry at launch; sol was probed
   successfully before the census run.
2. **`GLM-5.3` -> `glm-5.3-flash`** (hcnsec). `GLM-5.3` is listed on the
   lane but every request returned `model_not_found` / no channel under the
   auto group; `glm-5.3-flash` answered a one-item probe successfully.
   Same model family; non-producer of every audited panel.
3. **`Qwen3.8-Flash-Next`** completed all 230 items.
4. **`gpt-6.2-sol`** was rate-limited (`HTTP 429`, token rate limit) and
   stopped at 165/230 after three resumes. Its partial sheet is archived as
   `coder_gpt62sol_PARTIAL_165of230.jsonl` and is excluded from the
   registered endpoints; the paper reports the three coders that completed
   the census, not the planned four. This follows the protocol's kill gate:
   an unreachable coder is recorded as unavailable and the remaining coders
   stand.
5. **`GLM-5.3-flash`** completed all 230 items.
6. **`MiniMax-M3.1-Flash`** completed all 230 items; its registered primary
   score is the 191-item conflict-free subset (E31-MiniMax excluded), on
   which it agrees 191/191. Its four full-census divergences all lie in its
   own panel and are excluded from that primary score.

The item set, blinding, seed, rubric, endpoints, and exclusions are unchanged
from the registration. The sheet hashes are in `full_census_meta.json`
(`sha256_blind = fb564cf2c67c44d1e2ba57af8657beeb59d530c9a2413cbece3ccdbac97cd878`,
`sha256_key = 7ef47927aaf81d2fa16c1a79241f671d474daa76f2b219a97e6a4fd40cec2572`).
