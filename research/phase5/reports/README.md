# Empirical Audits & Database Reports (`Phase 5`)

This directory contains all real-data audits on public Bell-test, CMB, and quasar datasets, as well as the Neon PostgreSQL run inventory.

## Key Empirical Reports

- **NIST Loophole-Free Bell Audits:**
  - `nist_19_45_empirical_audit.json` & `nist_19_45_deep_dive.json`: $182{,}652{,}095$ trials; setting–setting mutual information $I(X;Y)=4.787\times 10^{-9}$~bits, Eberhard $J=+1.103\times 10^{-5}$ ($+2.42\sigma$), Hall $M=3.71\times 10^{-5}$.
  - `nist_02_54_vacuum_memory_audit.json` & `nist_02_54_multidelay_transition_audit.json`: $203{,}681{,}006$ trials ($100\,\mathrm{kHz}$ / $10\,\mu\text{s}$ spacing); $J=+1.392\times 10^{-5}$ ($+3.45\sigma$), 20-block bootstrap multi-delay $R(\tau)$ (`10–500 us`, all 4 transitions) is null (`|Z| <= 1.96 sigma`).
  - `nist_02_54_subtrial_slot_audit.json`: Sub-trial arrival-slot (`bit 0..15`) timing test across all 4 transitions on `02_54` (20-block bootstrap: Alice `|Z| <= 1.59`, Bob `|Z| <= 1.87 sigma`).
- **Hensen et al. (2015):**
  - `hensen_2015_empirical_audit.json`: $245$ trials; $\mathrm{CHSH}=2.4225\pm 0.2038$ ($p=0.0392$), Hall $M=0.1408$, $Q_1\,\delta^*=+0.1306$.
- **Planck 2018 PR3 & Valentini Low-$\ell$ Test:**
  - `valentini_planck_lowl_test.json`: Tests large-scale suppression $k_Q$ against $\ell=2\text{--}30$ ($\Lambda\mathrm{CDM}\ \chi^2=20.14$). Excludes $k_Q=10^{-3}\,\mathrm{Mpc}^{-1}$ ($\Delta\chi^2=+40.28$); $k_Q=2\times 10^{-4}\,\mathrm{Mpc}^{-1}$ remains allowed ($\Delta\chi^2=-1.69$).
- **Planck PR3/PR4 $\times$ Quaia All-Sky Quasar Audits (`quaia_G20.0.fits`):**
  - `planck_pr4_lensing_quaia_audit.json`:
    - SMICA $T$ ($\ell\le 30$) $\times$ $z>3$ density ($N=18{,}874$): $r=+0.00756$ ($+0.92\sigma$, $p=0.3460$).
    - SMICA $T$ ($\ell\le 30$) $\times$ color bit $X=(\mathrm{BP}-\mathrm{RP}>\mathrm{med})$ ($N=530{,}364$, $|b|\ge 30^\circ$): $r=-0.017058$ ($-0.98\sigma$, $p=0.3310$).
    - Planck PR4 NPIPE lensing $\kappa$ ($8\le\ell\le 400$, $N=512{,}710$): positive control $r(\kappa, Q_{\mathrm{density}})=+0.02352$ (**$+14.28\sigma$**); static color proxy $r(\kappa, X)=+0.001452$ ($+0.97\sigma$, $p=0.3000$; exploratory null correlation on static $\mathrm{BP}-\mathrm{RP}$, not a model-independent coupling limit without a physical transfer function).
  - `planck_pr3_polarization_quaia_audit.json`:
    - SMICA $E$-mode ($2\le\ell\le 60$, $N=530{,}225$): $r=-0.018126$ ($-1.34\sigma$, $p=0.1450$).
    - SMICA $B$-mode kill-test (apodized mask, $|b|\ge 45^\circ$, $1/\sin|b|$ dust detrending, $N=326{,}691$, $500$ mocks): $r=+0.010357$ ($+1.07\sigma$, $p=0.2860$).
  - `cosmic_bell_2018_planck_audit.json`: Checks the exact 3 Cosmic Bell 2018 quasar directions (`B0350-073`, `B0422+004`, `J0831+5245`) on Planck $T, E, B, \kappa$ (all $-1.73\sigma$ to $+1.66\sigma$; pairwise $p=0.1925\text{--}0.6861$).
  - `quasar_optical_polarization_planck_audit.json`: Cross-correlates 355 polarized quasars (`J/A+A/441/915`, Hutsemékers+ 2005) against Planck $Q/U$ (`+0.93 sigma`, `p=0.3435`) and $T, E, B, \kappa$ (all `-1.31` to `+1.33 sigma`).
  - `cosmic_bell_2018_counts_audit.json`: NPA $Q_1$ & Hall $M$ audit on Cosmic Bell 2018 Pair 1 (`N=17,633`, `S=2.6457`, `M>=0.2152`, `Q1_FEASIBLE`) and Pair 2 (`N=12,420`, `S=2.6281`, `M>=0.2094`, `Q1_FEASIBLE`).
  - `eth_zurich_2023_audit.json`: Storz et al. (Nature 2023) superconducting-circuit Bell test (`N=1,048,575`, `S=2.07473 +/- 0.00334`, `I(X;Y)=2.067e-7` bits, `Q1=+0.2660`); 32-block bootstrap multi-delay $R(\tau)$ (`lags=1..50`) is null across all 4 transitions (`|Z| <= 1.14 sigma`).
  - `rosenfeld_2017_atoms_audit.json`: Rosenfeld et al. (PRL 119, 010402, 2017 / Zenodo 22936124) entangled-atom Bell test (`20,403` heralded pairs across `2016-04-15` and `2016-06-14`); setting-switch & $\Delta t$ splits are all null (`Z = -0.46` to `+0.70 sigma`).
  - `desi_dr1_qso_planck_pr4_audit.json`: `1,223,391` DESI DR1 spectroscopic quasars $\times$ Planck PR4 $\kappa$ (density positive control `+3.90 sigma`; squeezed bispectrum `-1.35 sigma`, `p=0.1880`; weighted `Z`-residual null in `NGC` at `-0.84 sigma`, `p=0.4033`, with regional `SGC` offset `-3.51 sigma`).
- **Neon PostgreSQL & Archive Audits (`PHYS-04*`, `PHYS-05*`):**
  - `PHYS-04E_NEON_INVENTORY_20261117T060515Z.json` and `PHYS-04F_RECORD_RECONCILIATION_20261117T060708Z.json` snapshot the Neon PostgreSQL table schemas, row counts, and reconciled run records.
