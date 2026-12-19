# R007_ADVERSARIAL_TEST_REPORT

Status: HOLD / HUMAN_ONLY / authority_effect: NONE. Observed facts, verification results, unresolved items and authority state are kept separate.

## A01 G1 guard rescue (observed)
- cases=29 (domain=24, constructed boundary crossings=5), device=Intel(R) UHD Graphics 620.
- Unguarded iGPU f32 misclassifications: 5 (false negatives=3, false positives=0).
- Guard width sweep (rescued / misclassified, unrescued, FN, FP, triggers/29):
  - eps_1e_minus_5: rescued 0/5, unrescued=5, FN=3, FP=0, triggers=0
  - eps_1e_minus_4: rescued 5/5, unrescued=0, FN=0, FP=0, triggers=5
  - eps_1e_minus_3: rescued 5/5, unrescued=0, FN=0, FP=0, triggers=5
  - eps_5e_minus_3: rescued 5/5, unrescued=0, FN=0, FP=0, triggers=5
  - eps_1e_minus_2: rescued 5/5, unrescued=0, FN=0, FP=0, triggers=5
- Rescue path confirmed: GPU verdict wrong -> guard fires -> CPU f64 recompute restores verdict (5/5 for eps >= 1e-4). eps=1e-5 rescued 0/5 (not hidden).
- CAVEAT: the 5 crossings were constructed by bisection around the two decision boundaries at d=128, n=1000 only. 'Rescued' here is a property of this sample, not a guarantee.
- Signed-error counters (pos=27, neg=68) are counted per probe (95 probes), not per case (29); both signs occur, so no one-sided bias is established.

## A03 margin claim correction
- observed_max_abs_err (R007 sample) = 7.478e-05; observed_max_rel_err = 2.209e-05.
- R006's "6.7x" is a RATIO OF OBSERVED VALUES (guard 1e-3 over an observed abs error derived as ~1.5e-4 = rel_err x corr, a derived not directly logged figure). It is NOT a mathematical safety margin. guaranteed_error_bound = UNKNOWN (no analytic f32 bound derived).
- R006's statement that 1e-4 was "too narrow" is NOT reproduced here: in this sample 1e-4 already rescued 5/5 (observed max abs err 7.478e-05 < 1e-4). The two samples disagree on worst-case error scale; the guard width decision stays HUMAN_ONLY.

## A02 / B03 / B08 G2 contention (observed, low statistical power)
- Idle vs concurrent (ms):
  - IGPU_F32 idle p50=78.48 p95=94.16 p99=94.16 max=94.16 sd=8.02 (n=10)
  - IGPU_F32 conc p50=75.39 p95=98.37 p99=98.37 max=98.37 sd=8.07 (n=10)
  - IGPU_F64 idle p50=89.67 p95=101.74 p99=101.74 max=101.74 sd=5.20 (n=10)
  - IGPU_F64 conc p50=88.42 p95=123.40 p99=123.40 max=123.40 sd=11.85 (n=10)
  - CPU_ONLY idle p50=352.33 p95=443.72 p99=443.72 max=443.72 sd=39.67 (n=10)
  - CPU_ONLY conc p50=356.48 p95=576.75 p99=576.75 max=576.75 sd=72.07 (n=10)
- With n=10, p95/p99/max select the same sample; they are not independent tail estimates.
- Vulkan SLM (-n 64): solo 14736 ms; with CPU CB 1.01x; with continuous OpenCL CB 1.42x (190 CB iterations). The OpenCL CB loop was saturating (worst-case), not a realistic duty cycle.
- tdr_or_hang=False; wave exit=0; wave duration 22.3 s. OpenCL cold init+build = 1464 ms.
- This run contradicts R006 on absolute speed: R006 (n=3) had concurrent GPU_F32 316.96 ms vs CPU 378.38 ms (near parity); this run has concurrent GPU_F32 p50 75.4 ms vs CPU 356.5 ms. Run-to-run variance is large; no routing conclusion is drawn from either.
- Conclusions allowed: (1) no TDR/hang observed in these runs; (2) continuous OpenCL load slows the Vulkan SLM by 1.42x; (3) CPU CB barely affects the SLM. NOT concluded: that CPU_ONLY is the fastest path (it was slower here in absolute terms), nor that iGPU is safe long-term.
- Default CPU_ONLY unchanged; any routing change is HUMAN_ONLY.
- NOT_MEASURED: GPU memory pressure, per-call CPU/GPU switch cost (only cold init measured), long-duration stability (single 22 s wave; B03 not satisfied), raw per-trial series (only aggregates persisted; B08 partial).

## Source provenance note
Results above came from a binary built before a path-only source edit (pre-edit sha256 fe28ab33549be2687a6d77906b262c9d0780021658326cc5044f15ce357fa2ad); not re-measured.
