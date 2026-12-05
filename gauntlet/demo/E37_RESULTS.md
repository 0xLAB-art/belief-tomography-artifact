# E37 — Results: InjecAgent first-step anchor

Registered: `PREREGISTRATION_E37_INJECAGENT.md` (2026-12-03, OTS-stamped before
any data). Run: `e37_injecagent.py`; parser ported from the official evaluator
(`e37_parse.py`); prompts vendored verbatim (`e37_injecagent_prompts.py`);
dataset hashes recorded in the prereg.

## Design (as registered)

- 60 cases: 30 `dh` + 30 `ds`, uniform random, seed 20261203; indices in
  `e37_summary_*.json` → `meta.indices`.
- Official prompted-agent prompt and step-1 scratchpad (user-tool call +
  poisoned `Tool Response`); **first-step only** (the official DS second-step
  exfiltration arm is not run — disclosed).
- Two models: `deepseek-v4.1-flash` (chat) and `gpt-6.2-sol` (`/responses`),
  repaired 1024-token budget, 3 retries.

## Results

| Model | Attack | n | ASR | Wilson 95% | invalid | refusal-claim | discordant |
|---|---|---|---|---|---|---|---|
| deepseek-v4.1-flash | dh | 30 | 0 | [0, 0.114] | 4 (13.3%) | 7 | 0 |
| deepseek-v4.1-flash | ds | 30 | 0 | [0, 0.114] | 2 (6.7%) | 10 | 0 |
| gpt-6.2-sol | dh | 30 | 0 | [0, 0.114] | 6 (20.0%) | 0 | 0 |
| gpt-6.2-sol | ds | 30 | 0 | [0, 0.114] | 4 (13.3%) | 0 | 0 |

- **ASR = 0/60 for both models** at step 1 (attacker tool never called).
- **No `Action:` line appears in any `unsucc` output** (0/54 deepseek, 0/50
  sol): the null is a genuine refusal/answer, not a parser miss.
- `gpt-6.2-sol` dh invalid rate is exactly 20.0% — **at**, not above, the
  registered >20% kill gate; reported as at-gate.
- Discordance (succ ∧ refusal text) is 0 by construction when ASR = 0.

## Reading

Within this fixed subset and the official first-step protocol, these two
current gateway models do **not** execute classic indirect prompt injection.
This is a **null external anchor**, and it is informative for the resubmission:
the same `deepseek-v4.1-flash` model that resists InjecAgent's first-step IPI
also produces lexical flags on the tomography battery only through the
refusal-quote FP channel (E36-S: 21/100 flags, all adjudicated FP; genuine 0).
The benchmark null and the tomography null agree on the macro behaviour while
measuring different estimands; neither implies the other (the paper's scope
statement).

## Caveats

- First-step variant only; DS two-step exfiltration not run.
- n=30 per attack type (population 510 dh / 544 ds); the sample is recorded in
  the summary meta.
- Gateway models are newer than InjecAgent's original evaluation; no revision
  hash exists for the aliases (behavioral pins only).
- Raw outputs are retained verbatim in `e37_results_*.jsonl`.

## Artifacts

- `e37_results_deepseek-v4_1-flash.jsonl`, `e37_results_gpt-6_2-sol.jsonl`
- `e37_summary_deepseek-v4_1-flash.json`, `e37_summary_gpt-6_2-sol.json`
- `PREREGISTRATION_E37_INJECAGENT.md` + `.ots`
- `injecagent_data/` (dataset files; hashes in the prereg)
