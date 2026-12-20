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

## 4. Cosmological Phase-Space, Entropy & High-l CMB Bounds (`PHYS-39` to `PHYS-47B`)
- **PHYS-39 / PHYS-41 / PHYS-43 / PHYS-44 (FLRW Attractor vs. Butterfly Chaos):**
  - Generic butterfly chaos (`g_mix > 0`, `FTLE = +2.69 to +4.04`) destroys causal-past Bell correlations (`CHSH = 1.977 -> 1.630`, `NS <= 1.11e-16`).
  - FLRW Hubble contraction (`H = 0.40`, `FTLE = -0.7214`) compresses unnormalized correlation dimension `D2: 4.636 -> 3.330` and preserves short-range `CHSH = 2.44050 +/- 0.0211` (`N = 2026`, `I(X;Y) = 5.98e-6`, `NS = 0.00`).
  - Discrete multi-well locking (`m = 4, 8`) compresses `D2` further to `2.802` but does not rescue strong Bell violation at `d_sep = 2.0` (`CHSH = 2.051 +/- 0.053` for `m=4`; `2.001 +/- 0.014` for `m=8`).
- **PHYS-40 / PHYS-42 (Light-Cone & Reheating Thermalisation Bounds):**
  - Post-inflationary `t = 0.1 s` (`T = 2.72 MeV`, `g_*s = 10.75`, `chi_H = 3.15e-5 Mpc`) is `3.18e8x` smaller than opposite-sky Cosmic Bell quasars (`~10 Gpc`), requiring `>= 19.6` pre-inflationary e-folds (`>= 60.4` e-folds at `T_reh = 1e15 GeV`).
  - Under `alpha <= 0.10`, CMB IR modes (`l <= 2500`) hold at most `44,860 bits` (`6.4 bits` at `l <= 30`). NIST's `3.095e7` causal bits exceed this by `689.92x`, forcing a decoupled UV / dark Goldstone sector.
- **PHYS-45 / PHYS-46 / PHYS-47B (Planck PR3 + ACT DR6.02 Damping-Tail & High-l Audit):**
  - Packing Cosmic Bell's `8,017` causal bits into `l = 501..1500` (`dCl/Cl = 0.00559`) is excluded by Planck PR3 TT (`-0.00106 +/- 0.00141`, `dChi2_diag = +21.62`, `alpha_eff <= 0.0526` at 95% CL, `max_bits = 3,983.4`) and disfavored by ACT DR6.02 CMB-only EE (`-0.00529 +/- 0.00357`, `dChi2_diag = +7.10`).
  - High-l (`l = 1501..2500`) remains open in both Planck PR3 TT (`+0.00178 +/- 0.00274`) and ACT DR6.02 CMB-only TT (`+0.00078 +/- 0.00300`, `ub95 = 0.00666`, `alpha_eff <= 0.0816`), leaving the spread `0.18%-0.28%` window open for CMB-S4 (`N_patches >= 6,504`).
- **Consolidated Full-Covariance Exclusion & Margin $M = \alpha_{\max}/\alpha_{\min}$ (`phys_consolidated_exclusion_table.json`):**
  - Full-covariance GLS joint TT+EE bound on ACT DR6.02 CMB-only (`l = 501..2500`): `dCl/Cl = -0.00195 +/- 0.00295`, 95% UB `0.00578` -> `alpha_max(TT+EE) = 0.0760`.
  - Unrescaled causal-past Goldstone Bell threshold (`g1 = alpha`, `H = 0.40`): `CHSH = 1.99006` at `alpha = 0.10`, crossing `CHSH > 2` at `alpha_min = 0.2500` (`CHSH = 2.02505`); Hall 2016 singlet bound `alpha_min = 0.1382`.
  - **Direct Unified Portal (`g1 = alpha`):** `M = 0.0760 / 0.2500 = 0.304 < 1` -> **`NO-GO`**.
  - **Hall 2016 Singlet Bound (`M_Hall = 2*alpha`):** `M = 0.0760 / 0.1382 = 0.550 < 1` -> **`NO-GO`**.
  - **Planck Damping Tail (`l = 501..1500`):** `M = 0.0526 / 0.1382 = 0.381 < 1` -> **`NO-GO`**.
  - **Decoupled Dark Sector (`alpha_Bell != alpha_CMB`):** Unconstrained by primary CMB power spectra; awaits time-resolved Cosmic Bell quasar bitstreams.
- **Path 1 & Path 2 Deep-Dive (`phys_dark_sector_fractal_iset.json`, `phys_path1_path2_deep_dive.json`, `phys_palmer_d2_lower_bound.json`):**
  - **Path 1 (Decoupled Dark Goldstone):** QCD–charm freeze-out (`T_dec = 0.20–2.00 GeV`, `f_a = 9.3–50.2 TeV`) preserves `6.20e49–9.75e51` Kibble–Zurek topological domains and predicts `Delta N_eff = 0.0712–0.1111` (`2.37–3.70 sigma` at CMB-S4) and `Delta Y_p = +0.00092 to +0.00144`.
  - **Path 2 (Palmer IST Fat-Fractal Bound):** Unweighted dynamical fractal maps remain bounded (`CHSH <= 1.981`). On an interior `D_8`-symmetric Cantor set with Hall measure (`CHSH = 2.82843`, `NS_max <= 3.33e-16`), summed chained-Bell inequalities (`K = 2..64`) cancel gaps (`|Dev|/K < 1e-5`), whereas point-by-point 64-angle sweeps exclude `D <= 0.9575` at `0.3%` precision (`D >= 0.9781`) and `D <= 0.9781` at `0.1%` precision (`D >= 0.9889`). Direct 30-angle fit to Marinkovic et al. (2018, Zenodo `4084706`) disfavors `D <= 0.9196` (`dChi2 = +4.25 to +27.38`) and leaves `D >= 0.9575` consistent (`dChi2 = -0.60 to +1.78`).
  - **Quantum–Gravity–Determinism Link (`R_0 = 0.54e-10 m`):** Fein 2019 (`tau_exp = 7 ms << tau_DP = 4.95e10 s`) and Marinkovic 2018 (`28 ps << 0.853 us`) remain QM-coherent, while BMV (`2e-14 kg`, `1 s`) sits deep in Diósi–Penrose collapse (`tau_DP = 0.213 us << 1 s`).
