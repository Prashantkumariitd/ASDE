# ASDE Superdeterminism & Cosmology Synthesis (4 Dec 2026)

## 1. Established Theoretical & PDE Results (`PHYS-09-08` to `PHYS-31C`)
- **PHYS-09-08:** Resolved NPA Q1 solver disagreement. `d <= 2.0` Gaussian toy tables are `Q1_INFEASIBLE`; `d = 4.0` sits on `Q1_BOUNDARY` (`delta* ~ -7e-8`).
- **PHYS-10 to PHYS-13:** 1-mode causal-past field forces `I(X;Y) >= 0.00675` bits (falsified by NIST). 2-mode causal field (`phi_1, phi_2`) achieves `I(X;Y) = 0.00000` bits.
- **PHYS-14 to PHYS-16:** Fixed rotationally invariant detector laws on uniform `phi` fail to beat `CHSH <= 2` (`1.95-1.99`).
- **PHYS-17 to PHYS-27:** Causal-past source emission with 2-parameter `SO(3)`-invariant potential `V = -(x.y)[3.3989 u - 0.5249 tanh(8u)]` hits `CHSH = 2.408` (`Q1 delta* = +0.149`) in causal regime and `CHSH = 2.8284` (`Cont RMS = 0.012`, `Q1 delta* = +6.13e-6`) in ideal regime.
- **PHYS-29 to PHYS-31C:** Unstabilized amplitude fluctuations blow up to `CHSH = 3.996` (`Q1_INFEASIBLE`). Mexican-hat Goldstone stabilization (`lam_MH = 20-50`) in a real 1+1D relativistic Klein-Gordon PDE recovers **`Cont RMS = 0.02344`, `CHSH = 2.80345`, `Q1 delta* = +8.829e-3` (`Q1_FEASIBLE`)**.

## 2. Empirical Data Audits
- **NIST `19_45` (`182,652,095` trials):** `I(X;Y) = 4.787e-9` bits, Eberhard `J = +1.103e-5` (`z = 2.42 sigma`), `Min Hall M = 3.71e-5`.
- **Hensen 2015 (`245` electron-spin trials):** `CHSH S = 2.4225 +/- 0.2038` (`p = 0.0392`), `Min Hall M = 0.1408`, `Q1 delta* = +0.1306` (`Q1_FEASIBLE`).
- **Planck 2018 PR3 (`|b| >= 20 deg`, `NSIDE=64`):** `CMB RMS = 75.71 uK`, `corr(15-35d) = -0.00971`, `corr(>165d) = -0.02084`. Rules out standard curvature `zeta` (`alpha = 1.0`) as the common-cause field; requires a decoupled dark Goldstone sector (`alpha <= 0.10`).
- **Valentini Low-l Test (`l = 2..30`):** `k_Q = 1e-3 Mpc^-1` excluded (`Delta chi2 = +40.28`); `k_Q = 2e-4 Mpc^-1` allowed (`Delta chi2 = -1.69`).

## 3. Infrastructure (`Phase 6`)
- Added `asde/director.py` (`ResearchDirector`, `AutonomousController`), passed interrupted-resume acceptance test (`run_phase6_6c0b307c90d94f92`), and executed Valentini swarm run (`run_phase6_830e3238a47a49e7`).
