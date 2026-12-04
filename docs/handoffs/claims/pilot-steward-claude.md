# Claim: pilot-steward

| Field | Value |
| --- | --- |
| Item | Make the structure visible and the code runnable (module map, run report, runner, smoke tests, CI) |
| Agent | Claude (steward pilot) |
| Branch | `agents/pilot-steward` |
| Base | `main` at `7e8fb577bd3eb8da2e358d691164a9fee5c75f9b` (same commit as `dev` and `qa` at start) |
| Target | `dev` |
| Started | 2026-12-04T17:15Z |
| Status | delivered for review (pull request to `dev`); see `docs/handoffs/pilot-steward-handoff.md` |

## Paths this claim adds

- `MAP.md`
- `run_all.py`
- `requirements.txt`
- `.gitignore`
- `tests/test_smoke.py`
- `checks/run_report.md`
- `.github/workflows/ci.yml`
- `docs/handoffs/claims/pilot-steward-claude.md`
- `docs/handoffs/pilot-steward-handoff.md`

## Path this claim appends to

- `README.md` (one new section at the end; existing text unchanged)

## Paths this claim does not touch

`index.html`, `results.md`, `RESEARCH_ARCHIVE.md`, `pages/`, `assets/`, `outputs/`, `applications/`, the eight `omega_stability_tests*.py` scripts, the tracked `__pycache__/` directories.

## Other branches seen at start

No open pull requests. Branches on origin without an open PR: `claude/prime-forms-plates`, `codex/conjectural-recaman`, `codex/omega-tower-wave-visual`, `codex/prime-forms-readme`. Compared with `main`, they differ in `README.md`, `index.html`, `assets/`, `pages/` and one new script (`collatz-recaman-odds.py` on `claude/prime-forms-plates`).
