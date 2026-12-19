# R007_HUMAN_REVIEW_CHECKLIST

Status: R007_PRE_RELEASE_HOLD. No push / upload / canonical promotion / threshold relaxation was performed. Nothing here is a safety guarantee.

## Verified in sandbox (observed)
- [x] Rust: clippy -D warnings 0; tests default 11, audit 13, igpu 13, all-features 15; panic 0.
- [x] F-05 (B01): default rlib/executor exe symbols, exports, strings = 0; audit positive controls > 0.
- [x] Conservation 426+372+552=1350; Python parity: reference 6 cases, B04 4/4 verdict match.
- [x] A01 rescue path observed (constructed cases, d=128 n=1000). A04/A05/B05 implemented with tests.

## HUMAN_ONLY decisions (open)
- [ ] Guard width: 1e-4 vs 1e-3 (data from two samples disagree on worst-case error; no proven bound).
- [ ] CPU/iGPU routing change (default CPU_ONLY retained; G2 data insufficient for a decision).
- [ ] A04: independence_group is a self-declared label; SOLO_TWO_STEP minimum delay (60 s) is a placeholder; production key provisioning / rotation / HSM / approver registry source = UNKNOWN.
- [ ] proposal_vocab adoption (HOLD_UNCERTAIN / HOLD_UNVERIFIED / STALL_WINDOW / WORK_CAP): not promoted.
- [ ] BLOCKER-01..04 remain OPEN. Distribution stripping/PDB policy: UNKNOWN.

## Partial / not achieved
- B02 domain limited to d=128 n=1000; B03 not long-duration; B08 n=10, raw series not persisted; GPU memory and switch cost NOT_MEASURED.
- Source commit SHA UNKNOWN (no VCS).
