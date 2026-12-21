# ATG Dimensional Circuit Breaker — v0.7.0-prerelease (Reference Implementation)

> **Language Authority**: English is the **primary / authoritative** text for this dataset card; Japanese follows as a **secondary, non-authoritative** summary. English prevails on any discrepancy.  
> **Governance Status**: `verdict: HOLD` | `authority_effect: NONE` | `canonical_effect: NONE` | `human_gate: HUMAN_ONLY` | `atg_theorem_claim: NOT_APPLICABLE` | `BLOCKER-01..04 (OPEN)`  
> **License**: **`Apache-2.0`** (root `LICENSE` staged in R015; zero external Rust dependencies; zero GPL/AGPL linkage).  
> **Scope**: Isolated sandbox / pre-release reference implementation utilizing ATG perimeter-based geometric constraints. **NOT** a live production SLA.

## Overview (Authoritative / English)
This dataset mirrors the sealed pre-release reference implementation (`v0.7.0-prerelease` / `R007`) of the **ATG Dimensional Circuit Breaker**, governed under **Ingridge OS** deterministic gates.

- **Canonical GitHub Repository**: https://github.com/Yamrail/yr-atg-circuit-breaker
- **Pinned GitHub HEAD SHA**: `9aa8f4cce7a7e8fc70072c29b9ea6da808a139f8`
- **Default Routing**: `CPU_ONLY` (zero-dependency Rust core + stdlib Python reference parity). Optional OpenCL iGPU offload (`IGPU_F32` / `IGPU_F64`) is strictly opt-in experimental; per human-confirmed decision **`HD_02 = KEEP_1E_4_PLUS_CPU_FALLBACK`** (R011 `STAT_03` / R016), the CPU `f64` boundary re-verification guard width is kept at **`1e-4` with CPU `f64` fallback** (auto-relaxation to `1e-3` is rejected).
- **F-05 Isolation**: Executor plane receives closed-vocab `TripCode` / exit codes only; raw metrics and `CB_SNAPSHOT_V1` evidence remain isolated to the audit plane.
- **Proposal Vocabulary**: `proposal_vocab=true` (`HOLD_UNCERTAIN`, `HOLD_UNVERIFIED`, `STALL_WINDOW`, `WORK_CAP`) is published as-is pending `HUMAN_ONLY` canonical promotion.

## Architectural Positioning & Scope Distinction (vs. Prior Art)
This reference implementation is **not** a learned representation-control method, a prompt-based guardrail, or a generic policy engine. Its architectural boundary is defined by four combined properties:

1. **Non-Learned Geometric / Spectral Trip (vs. Learned Circuit Breakers)**: Unlike representation-rerouting approaches (e.g., Zou et al., 2024) that modify model weights via training data, or spectral hallucination detectors (e.g., EigenScore) without fail-closed execution contracts, this breaker uses deterministic ATG perimeter / eigenvalue-gap / stall-window boundaries at runtime.
2. **Binary-Level Dual-Plane Isolation — F-05 (vs. TEE/HSM-Only or App-Layer Isolation)**: Executor-plane builds (`default`) return closed-vocabulary `TripCode` / exit codes only and are audited at the binary/symbol/string level (`0` leak hits) without requiring dedicated TEE/HSM infrastructure; raw metrics, `CB_SNAPSHOT_V1`, and `CBTOK1`/HITL bindings remain isolated in the `audit` plane.
3. **Zero-Dependency Rust Core + Stdlib Python Parity**: Both the Rust core (`std` only) and Python reference (`stdlib` only) enforce strict fail-closed contracts on unknown events, misrouted assets, and non-canonical namespaces (`yr.asset.*`).
4. **CPU-Canonical `f64` + Opt-In iGPU `f32` Boundary Guard (`HD_02: KEEP_1E_4_PLUS_CPU_FALLBACK`)**: Defaults to `CPU_ONLY`; optional OpenCL iGPU `f32` offload re-verifies narrow-eigenvalue-gap boundary neighborhoods (`1e-4` guard threshold) via CPU `f64` fallback per human-confirmed `HD_02`.

*(Note: This section documents technical scope distinctions based on public literature as of 2026-12-19 and makes no legal claim regarding patentability or freedom-to-operate.)*

### Known Limitations & R010/R011 Measured Operational Constraints (Disclosed)
- `BLOCKER-01..04` remain `OPEN` (production key provisioning, HSM, approver registry, and `SOLO_TWO_STEP` 60s delay placeholder).
- **R011 `STAT_03` (`f32` Boundary Error & `HD_02` Policy Hold)**: Measured narrow-gap boundary error reached **`max_abs_err = 8.189e-05` at `d=256, n=128`** (vs **`7.478e-05` at `d=128, n=1000`**), approaching the `1e-4` guard threshold. Analytic `f32` error bound remains `UNKNOWN`; per human-confirmed **`HD_02 = KEEP_1E_4_PLUS_CPU_FALLBACK`**, guard width stays at **`1e-4` + CPU `f64` fallback** (relaxation to `1e-3` rejected).
- **R010/R011 `STAT_02` (Bounded Soak, WDDM Spike & OpenCL RSS)**: Isolated soak testing was bounded to **`120s` / `18,690` iterations** (not long-duration production endurance) and observed a Windows WDDM scheduling/driver latency spike of **`225.12 ms`** and OpenCL host RSS growth of **`+61.1 MB`**. Per-call switch cost and multi-hour GPU memory pressure remain `NOT_MEASURED`.

---

## 概要（副次要約 / Japanese — Non-Authoritative）

> 本節は英語版の副次要約です。英日間に齟齬がある場合は**英語（正本）が優先**されます。

本データセットは、**ATG の周長（perimeter）を利用した幾何学制約**に基づく **ATG サーキットブレーカー** のプレリリース参考実装（`v0.7.0-prerelease` / `R007`）のミラーです（隔離サンドボックス環境向け参考実装であり、本番 SLA ではありません）。

- **正本 GitHub**: https://github.com/Yamrail/yr-atg-circuit-breaker (`HEAD: 9aa8f4cce7a7e8fc70072c29b9ea6da808a139f8`)
- **ライセンス**: **`Apache-2.0`**（R015 でルート `LICENSE` ステージング済み、ゼロ外部依存 Rust＋Python 標準ライブラリ、GPL/AGPL クロスリンクなし）。
- **既定経路**: `CPU_ONLY`（ゼロ依存 Rust コア＋標準ライブラリ Python パリティ）。OpenCL iGPU オフロードはオプトイン実験機能であり、R011 `STAT_03` / R016 人間裁定 **`HD_02 = KEEP_1E_4_PLUS_CPU_FALLBACK`** に基づき、境界ガード幅は **`1e-4`＋CPU `f64` フォールバック** を維持します（`1e-3` 緩和は不採用、従来の「`eps = 1e-3` 固定」記述は撤回済み）。
- **ガバナンス**: Ingridge OS 統制下（`verdict: HOLD` | `human_gate: HUMAN_ONLY` | `authority_effect: NONE` | `canonical_effect: NONE` | `atg_theorem_claim: NOT_APPLICABLE` | `BLOCKER-01..04 (OPEN)`）。

### 既存研究・先行実装との立ち位置の違い（Positioning）
本実装は、学習ベースの表現制御（Zou et al. 2024 等の重み改変型 Circuit Breaker）や外部モデル依存のガードレールとは異なる設計領域に位置します。
- **非学習・決定論的幾何遮断**: ATG の周長（perimeter）・狭固有値ギャップ・停滞ウィンドウによる Fail-Closed 判定。
- **バイナリ／シンボルレベルの二面隔離（F-05）**: 専用 TEE/HSM を前提とせず、実行系ビルドから生指標・監査メタデータをシンボル／文字列レベルで 0 件隔離。
- **ゼロ外部依存 Rust＋標準ライブラリ Python 完全パリティ**: 未知イベント・誤配送・名前空間違反（`yr.asset.*` 以外）を終了コード契約で厳格拒否。
- **CPU `f64` 正本＋オプトイン iGPU `f32` 境界ガード（`HD_02 = KEEP_1E_4_PLUS_CPU_FALLBACK` 確定）**: 境界近傍（`1e-4` 閾値）を CPU `f64` 再検証へ自動フォールバックします（`1e-3` 緩和は不採用）。

### 既知の制限と R010/R011 実測運用制約（開示事項）
- `BLOCKER-01..04` は `OPEN`（本番鍵プロビジョニング、HSM、承認者レジストリ、`SOLO_TWO_STEP` 60 秒遅延プレースホルダ）。
- **R011 `STAT_03`（`f32` 境界誤差と `HD_02` 保留）**: 実測境界誤差は **`d=256, n=128` で `max_abs_err = 8.189e-05`**（対 `d=128, n=1000` の **`7.478e-05`**）であり、`1e-4` 閾値に近接。解析的 `f32` 誤差上界は `UNKNOWN` であり、人間裁定 **`HD_02 = KEEP_1E_4_PLUS_CPU_FALLBACK`** により **`1e-4`＋CPU `f64` フォールバック** を維持（`1e-3` 緩和は不採用）。
- **R010/R011 `STAT_02`（ソーク限界・WDDM スパイク・OpenCL RSS 増加）**: ソーク試験は **`120s` / `18,690` 反復**に限定されており、WDDM スパイク **`225.12 ms`** および OpenCL RSS **`+61.1 MB`** 増加が実測されています。長時間 GPU メモリ圧迫および呼出単位切替コストは `NOT_MEASURED` です。
