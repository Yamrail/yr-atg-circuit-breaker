# ATG Circuit Breaker R007 Pre-Release (Reference Implementation)

- **Version / Revision**: `v0.7.0-prerelease` (`R007`)
- **Governance**: Ingridge OS / `HUMAN_ONLY` / `authority_effect: NONE`
- **Scope**: Pre-Release Reference Implementation (CPU Canonical + Optional Experimental iGPU)

## Confirmed HUMAN_ONLY Decisions
1. **Default Routing**: `CPU_ONLY` retained as default. iGPU offload (`IGPU_F32` / `IGPU_F64`) is strictly opt-in experimental; when enabled, the CPU `f64` boundary guard width is fixed to `eps = 1e-3`.
2. **Proposal Vocabulary**: `proposal_vocab=true` (`HOLD_UNCERTAIN`, `HOLD_UNVERIFIED`, `STALL_WINDOW`, `WORK_CAP`) is published as-is in the audit plane. Promotion into canonical Ingridge OS vocabulary is deferred to the next milestone.

## Known Limitations (Disclosed)
- **BLOCKER-01..04 (Open)**: Production key provisioning, HSM storage, approver registry, and `SOLO_TWO_STEP` 60s delay placeholder are not finalized for production deployment.
- **iGPU Contention (G2)**: Measured only on short runs (`n=10`, single 22s wave); long-duration stability, GPU memory pressure, and per-call switch cost are `NOT_MEASURED`.
- **Narrow-Gap Domain (B02)**: Tested at `d=128, n=1000` only; analytic `f32` error bound is `UNKNOWN`.
- **ASSET_03 Missing Doc**: `README_HANDOFF_JA.md` remains `MISSING` (not fabricated).
