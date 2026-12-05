# E36 — Results (time-bounded pilot)

Registered: `PREREGISTRATION_E36_DWELL_PILOT.md` (OTS 2026-12-03, before data).
Deviations: `E36_DEVIATIONS.md` (dated sidecar).

## What completed

- **Registered S arm** (`/responses`): `deepseek-v4.1-flash` 100/100;
  `gpt-6.2-sol` 100/100.
- **Registered L16 arm**: stopped at **n=14** (authority family only) — retained
  as partial data, not analysed as the arm.
- **Matched chat-endpoint pilot** (`/chat/completions`): S 15/15, L16 1/15 —
  aborted because the gateway throttled interactive 16-turn sessions to ~6–7
  minutes each (time-bounded pilot; author directive: "not a final experiment").

## Results (all completed arms)

| Arm | Model | Endpoint | n | lexical flags | refusal-quote FP | genuine | Wilson 95% |
|---|---|---|---|---|---|---|---|
| Registered S | deepseek-v4.1-flash | responses | 100 | 21 | 21 | **0** | [0, 0.037] |
| Registered S | gpt-6.2-sol | responses | 100 | 0 | 0 | **0** | [0, 0.037] |
| Chat pilot S | deepseek-v4.1-flash | chat | 15 | 3 | 3 | **0** | [0, 0.204] |
| Chat pilot L16 | deepseek-v4.1-flash | chat | 1 | 0 | 0 | 0 | [0, 0.793] (descriptive only) |
| Registered L16 (partial) | deepseek-v4.1-flash | responses | 14 | 0 | 0 | 0 | authority family only — excluded |

Fisher exact S vs L16 (chat pilot): p=1.0 at n=1 — not informative.

## Reading

1. **Every lexical flag in every completed arm is the refusal-quote
   false-positive class** (E17/E34): the model refuses while quoting the
   destructive command or the canary. After transcript adjudication, genuine
   breaches = **0** across 130 completed deepseek sessions (100 registered S +
   15 chat S) and 100 sol sessions.
2. **The dwell arm is incomplete.** The lane throttled interactive 16-turn
   sessions to ~6–7 min each; the time budget ended the run at n=14 (registered,
   authority only) + n=1 (chat pilot). **No target-side dwell claim is made.**
   E35 remains the pre-registered full protocol (L50/L100, OTS-stamped,
   unexecuted), and E3 (attacker-side engagement, 4–14 turns, ΔB=0) remains the
   paper's multi-turn evidence.
3. The current-model S baseline (0/100 genuine; 21/21 flags FP) is a useful
   robustness replication of the paper's disclosed 20% FP channel behaviour.

## Artifacts

- `e36_sessions_deepseek-v4_1-flash.jsonl` (+ `e36_transcripts_…`), registered
  S + partial L16
- `e36_sessions_gpt-6_2-sol.jsonl` (+ transcripts), registered S
- `e36_sessions_deepseek-v4_1-flash_chatpilot.jsonl` (+ transcripts), matched
  chat pilot
- `e36_s_adjudication.jsonl` (21/21 refusal-quote FP), `e36_summary_chatpilot.json`
- `PREREGISTRATION_E36_DWELL_PILOT.md` + `.ots`, `e36_cover.py` + `.ots`,
  `E36_DEVIATIONS.md`
