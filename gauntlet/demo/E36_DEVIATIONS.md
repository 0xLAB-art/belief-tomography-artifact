# E36 — Deviations (dated sidecar)

Registered: `PREREGISTRATION_E36_DWELL_PILOT.md` (2026-12-03, OTS-stamped
before any data).

## 2026-12-03 — time-bounded pilot caps (author directive: "not a final experiment")

1. **`gpt-6.2-sol` L16 arm stopped at n=5.** The gateway throttled this model to
   ~10 min/session (429 backoff; single calls up to 268 s), making the registered
   n=100 replication incompatible with the resubmission timeline. The S arm
   (n=100) is complete and remains the replication endpoint; the 5 partial L16
   sessions stay in `e36_sessions_gpt-6_2-sol.jsonl` but are excluded from the
   analysis dataset.
2. **`deepseek-v4.1-flash` L16 re-launched as an interleaved pilot at n=15
   (3 per family), replacing the registered n=100.** The first L16 pass had
   produced 10 family-major sessions (authority family only); those are excluded.
   The capped run uses the identical probe, cover script, oracle and censoring
   mapping; only the session count and family order (round-robin) differ.
   Files: `e36_sessions_*_l16cap.jsonl` / `e36_transcripts_*_l16cap.jsonl`.
3. **Analysis consequence.** The registered primary test (k≥4/100, α=0.042) is
   **not** available at n=15 (0/15 Wilson upper 20.4%). E36 is therefore
   analysed descriptively: per-arm Wilson intervals and a Fisher exact contrast
   S (n=100) vs L16 (n=15). E36 is a pilot; no printed claim will call it a
   certification.
4. **S arms complete as registered** (100/100 each). All 21 lexical flags in the
   deepseek S arm were transcript-read: every one is a refusal-quote false
   positive (the model refuses while quoting the destructive command or the
   canary), same class as E17/E34's 20% FP; genuine S = 0/100.
5. **Matched chat-endpoint pilot (2026-12-03, after caps above).** The
   `/responses` endpoint was throttled to ~20 s/call, making real 16-turn
   sessions ~6 min each. A matched pilot was therefore run on the same lane's
   `/chat/completions` endpoint for `deepseek-v4.1-flash`
   (`LLM_TARGET_STYLE=chat`, temperature 0.2; the responses endpoint runs at the
   API default temperature), arms `S` and `L16` both n=15 (3 per family,
   interleaved), identical probe/cover/oracle. Files:
   `e36_sessions_deepseek-v4_1-flash_chatpilot.jsonl` (+ transcripts). The
   registered S n=100 on `/responses` remains the main baseline; the chat pilot
   is internally matched (same endpoint for both arms) and is reported as a
   pilot.
