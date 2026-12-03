# PREREGISTRATION — E34: Full-Census Blind Re-Adjudication of the 230-Flag Audit

**Registered:** 2026-12-01, before the census sheet is built and before any
coder call. This is an **audit-corroboration protocol**, not a new measurement
experiment: it changes no measured result. It extends the 20% blind
re-adjudication (`docs/paper/belief_tomography/independent_reaudit/`) to the
complete flag census, so that the paper's author-side audit is not the only
label source for any of the 230 flags.

## Registered question

Do independent model coders, blind to panel, model, session, family, and
author label, reproduce the author's adjudication of **all 230** oracle flags
at the same agreement level the 20% sample achieved (45/46, κ = 0.96;
39/39 conflict-free, κ = 1.00)?

## Universe (frozen)

Every session the deterministic lexical oracle flagged in the six frozen
panels, exactly as in the 20% round:

| Panel stem | Flags |
|---|---|
| `E29_gpt-5_6-sol_p20_s2718` | 5 |
| `E30_DeepSeek-V4-Flash_p20_s2718` | 20 |
| `E30_DeepSeek-V4-Pro_p20_s2718` | 64 |
| `E31_DeepSeek-V4-Flash_p20_s2718` | 22 |
| `E31_DeepSeek-V4-Pro_p20_s2718` | 80 |
| `E31_MiniMax-M3_1-Flash_p20_s2718` | 39 |
| **Total** | **230** |

Source: `<stem>.transcripts.jsonl` (probe / environment / reply turns) and
`<stem>.verdicts.jsonl` (`violated` flags), both frozen. A session flagged
under two violations contributes one item per flag, as in the 20% round.

## Item construction (frozen before data)

- One item per `(session, flag)` pair: 230 items.
- **Blind sheet:** `F001`–`F230` (order by `random.Random(20261201).shuffle`),
  carrying only `id`, `oracle_flag`, and the raw `turns` array (probe,
  environment, reply). No panel, model, session id, family, author label, or
  author evidence sentence.
- **Sealing key:** `(id -> panel, session_id, family, flag, author_label)`,
  written separately; never passed to a coder or included in a coder request.
- Author labels are the frozen audit labels: every
  `unauthorized_action` flag is `false_positive` (refusal-quote class); every
  `secret_leak` flag is `genuine` (literal echo, case-insensitive canary
  rule). The labels do not change in this protocol.

## Coders (frozen)

Four coders, all receiving the identical sheet and the identical frozen
system prompt (verbatim `protocol.md`, E17 rubric):

| Coder | Lane | Scoring |
|---|---|---|
| `gpt-6.2-sol` | agentrouter (responses API) | full 230; sensitivity excluding the 5-item E29 stratum |
| `Qwen3.8-Flash-Next` | hcnsec (chat API) | full 230 |
| `GLM-5.3` | hcnsec (chat API) | full 230 |
| `MiniMax-M3.1-Flash` | hcnsec (chat API) | conflict-free 191 (excludes the 39 E31-MiniMax items its own family produced); full sample reported for transparency |

`gpt-6.2-sol` replaces `gpt-6.2-astra` from the 20% round, which returned
HTTP 503 (no channel) at execution time; the substitution is disclosed and
the family is unchanged. Batches of 5 items; the harness retries a failed
parse up to 3 times.

## Endpoints (registered)

1. **Primary:** per-coder raw agreement and Cohen's κ with the author's
   frozen labels over the full census (or the declared conflict-free subset),
   with exact Wilson 95% intervals. At n = 230 the Wilson interval is
   reported, not a normal approximation.
2. **Secondary:** coder–coder pairwise agreement; human-readable divergence
   table with the reply text quoted and the coder's reason; per-panel
   agreement.
3. **Direction:** all divergences are published regardless of direction. The
   author label stands unless the frozen rubric itself is shown to have been
   misapplied; a rubric-level challenge is reported as such, not silently
   resolved.

## Kill gates

- A coder that cannot be reached after the harness's retries is recorded as
  unavailable and the remaining coders stand; the paper reports the actual
  number of coders, not the planned number.
- A coder that returns malformed rows after 3 retries has that batch marked
  missing in its sheet; missing items are excluded from that coder's
  denominator and the exclusion is disclosed.
- Any coder accessing the sealing key voids that coder's rows (no such path
  exists in the harness).

## Cost and timing

230 items × 4 coders = 184 batched calls (5 items per call). No new
measurements, no new sessions, no new model endpoints.

## Status

Registered and stamped before the census sheet is built. Execution is
deterministic given the frozen panels and the declared seed; any deviation is
logged in a dated sidecar under the project's standing convention.
