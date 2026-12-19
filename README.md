# ATG Dimensional Circuit Breaker (`v0.7.0-prerelease` / `R007`)

> **Governance Status**: `verdict: HOLD` | `authority_effect: NONE` | `canonical_effect: NONE` | `human_gate: HUMAN_ONLY` | `atg_theorem_claim: NOT_APPLICABLE` | `BLOCKER-01..04 (OPEN)`  
> **Scope**: Isolated sandbox / pre-release reference implementation utilizing ATG perimeter-based geometric constraints. **NOT** a live production SLA.

- **Default Routing**: `CPU_ONLY` (zero-dependency Rust core + stdlib Python reference parity).
- **Optional iGPU**: Opt-in experimental OpenCL offload with `eps = 1e-3` CPU `f64` boundary guard.
- **Hugging Face Mirror**: https://huggingface.co/datasets/YamRail/atg-circuit-breaker
- **Release Notes**: See `RELEASE_NOTES_R007_PRERELEASE.md` and `R007_HUMAN_REVIEW_CHECKLIST.md`.

## Architectural Positioning & Scope Distinction (vs. Prior Art)
This reference implementation is **not** a learned representation-control method, a prompt-based guardrail, or a generic policy engine. Its architectural boundary is defined by four combined properties:

1. **Non-Learned Geometric / Spectral Trip (vs. Learned Circuit Breakers)**: Unlike representation-rerouting approaches (e.g., Zou et al., 2024) that modify model weights via training data, or spectral hallucination detectors (e.g., EigenScore) without fail-closed execution contracts, this breaker uses deterministic ATG perimeter / eigenvalue-gap / stall-window boundaries at runtime.
2. **Binary-Level Dual-Plane Isolation — F-05 (vs. TEE/HSM-Only or App-Layer Isolation)**: Executor-plane builds (`default`) return closed-vocabulary `TripCode` / exit codes only and are audited at the binary/symbol/string level (`0` leak hits) without requiring dedicated TEE/HSM infrastructure; raw metrics, `CB_SNAPSHOT_V1`, and `CBTOK1`/HITL bindings remain isolated in the `audit` plane.
3. **Zero-Dependency Rust Core + Stdlib Python Parity**: Both the Rust core (`std` only) and Python reference (`stdlib` only) enforce strict fail-closed contracts on unknown events, misrouted assets, and non-canonical namespaces (`yr.asset.*`).
4. **CPU-Canonical `f64` + Opt-In iGPU `f32` Boundary Guard**: Defaults to `CPU_ONLY`; optional OpenCL iGPU `f32` offload automatically re-verifies narrow-eigenvalue-gap boundary neighborhoods (`eps = 1e-3`) on CPU `f64`.

*(Note: This section documents technical scope distinctions based on public literature as of 2026-12-19 and makes no legal claim regarding patentability or freedom-to-operate.)*

---

## 概要（Japanese Summary — Non-Authoritative）
本リポジトリは、ATG の周長（perimeter）を利用した幾何学制約に基づく **ATG サーキットブレーカー** のプレリリース参考実装（`v0.7.0-prerelease` / `R007`）です。Ingridge OS 統制下（`HOLD` / `HUMAN_ONLY`）で公開しています。

### 既存研究・先行実装との立ち位置の違い（Positioning）
本実装は、学習ベースの表現制御（Zou et al. 2024 等の重み改変型 Circuit Breaker）や外部モデル依存のガードレールとは異なる設計領域に位置します。
- **非学習・決定論的幾何遮断**: ATG の周長（perimeter）・狭固有値ギャップ・停滞ウィンドウによる Fail-Closed 判定。
- **バイナリ／シンボルレベルの二面隔離（F-05）**: 専用 TEE/HSM を前提とせず、実行系ビルドから生指標・監査メタデータをシンボル／文字列レベルで 0 件隔離。
- **ゼロ外部依存 Rust＋標準ライブラリ Python 完全パリティ**: 未知イベント・誤配送・名前空間違反（`yr.asset.*` 以外）を終了コード契約で厳格拒否。
- **CPU `f64` 正本＋オプトイン iGPU `f32` 境界ガード**: 境界近傍（`eps = 1e-3`）のみ CPU `f64` 再検証へ自動フォールバック。

