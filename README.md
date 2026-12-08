# ASDE — Causal-Past Goldstone Field & Empirical Superdeterminism Audits

**ASDE (Autonomous Scientific Discovery Engine)** is an open computational and empirical audit testing whether a **local, relativistically causal, measurement-dependent field** in the shared causal past can reproduce quantum Bell correlations while remaining consistent with:
1. **NPA $Q_1$ semidefinite feasibility** and strict no-signalling,
2. **Loophole-free Bell datasets** (NIST `19_45` & `02_54` ~386M trials; Hensen et al. 2015), and
3. **Cosmological observations** (Planck 2018 PR3 `T/E/B`, Planck PR4 NPIPE lensing $\kappa$, and 530k+ Quaia all-sky quasars).

---

## Executive Summary: What We Did, Why, and What We Found

| Track | What Was Tested | Key Result | Status / Implication |
| :--- | :--- | :--- | :--- |
| **1-Mode Causal Field** (`PHYS-10–13`) | Single shared scalar field in $J^-(S)\cap J^-(X)\cap J^-(Y)$ | Forces $I(X;Y) \ge 6.75\times 10^{-3}$ bits | **Ruled out** by NIST ($I(X;Y)=4.787\times 10^{-9}$ bits) |
| **2-Mode Goldstone PDE + SDE** (`PHYS-31C–35`) | Two-component Mexican-hat fields $(\mathbf{E}_1,\mathbf{E}_2)$ + forward Langevin SDE on $S^2$ | 3+1D: $3.65\%$ RMS, $\mathrm{CHSH}=2.70821$, $Q_1\,\delta^*=+4.19\times 10^{-2}$ | **Feasible**, zero $I(X;Y)$, uses $\tanh$ regulator |
| **Bilinear-in-$\lambda$ 3+1D** (`PHYS-36B`) | Removed $\tanh$ clamp ($g_2=0$) in phenomenological $w(\lambda\mid a,b)$ | $g_1\in[2.0, 2.3]$: $3.67\%$ ($12\times 12$ grid), $\mathrm{CHSH}=2.81801$, $Q_1\,\delta^*=+2.97\times 10^{-3}$ | **Numerically $Q_1$-feasible** reweighting without $\tanh$ |
| **Algebraic Mediator Action** (`PHYS-37`) | Eliminated auxiliary scalar $\chi$ ($\mathcal{L}_{\mathrm{med}}$, incl. $\alpha_1^2 u^2$) | $\alpha_1=0.5,\,\alpha_2=4.40$: $3.69\%$ ($12\times 12$ grid), $\mathrm{CHSH}=2.81424$, $\delta^*=+4.30\times 10^{-3}$ | **Algebraic effective interaction** (no $\partial_\mu\chi$ kinetic term yet) |
| **Causal Symplectic KG** (`PHYS-38`) | True forward-propagating $(\mathbf{E}_1,\mathbf{E}_2)$, zero future $(a,b)$ at $S$, $|\Delta H/H|=1.23\times 10^{-3}$ | $\mathrm{NS}\le 5.55\times 10^{-17}$; $\mathrm{CHSH}$ decays $2.79945 \to 1.88317$ for $d_{\mathrm{sep}}=0.5\to 4.0$ ($Q_1$ `optimal`) | **True causal-past dynamics** with finite correlation length |
| **NIST Lab Audits** (`19_45`, `02_54`) | ~386M trials: $I(X;Y)$, Eberhard $J$, and multi-delay $R(\tau)$ (`10–500 us`) | $02\_54$: $J=+1.39\times 10^{-5}$ ($+3.45\sigma$); 20-block bootstrap $R(\tau)$ null (`|Z| <= 1.96 sigma`) | **Null transition memory** (`10–500 us`, all 4 transitions) |
| **ETH Zurich 2023** (`Storz et al.`) | `1,048,575` superconducting-qubit Bell trials (30 m cryogenic link) | $S=2.07473\pm 0.00334$, $I(X;Y)=2.07\times 10^{-7}$ bits; 32-block $R(\tau)$ null (`|Z| <= 1.14 sigma`) | **Cross-platform null** on superconducting hardware |
| **Rosenfeld 2017** (Entangled Atoms) | `20,403` heralded atom-atom pairs across 2 runs (`Zenodo 22936124`) | $S=2.05\text{--}2.25$ ($Q_1$ feasible); switch & $\Delta t$ splits null (`|Z| <= 0.70 sigma`) | **Cross-platform null** on atomic spins |
| **Valentini Low-$\ell$ Test** | Planck 2018 PR3 ($\ell=2\text{--}30$) vs. suppression scale $k_Q$ | $k_Q=10^{-3}\,\mathrm{Mpc}^{-1}$: $\Delta\chi^2=+40.28$; $k_Q=2\times 10^{-4}$: $\Delta\chi^2=-1.69$ | **Model-specific** exclusion of $k_Q \ge 10^{-3}\,\mathrm{Mpc}^{-1}$ |
| **Planck $\times$ Quaia Quasars** | Static color proxy $X=(\mathrm{BP}-\mathrm{RP}>\mathrm{med})$ vs. SMICA $T,E,B$ & PR4 $\kappa$ | $\kappa$ density control: **$+14.28\sigma$**; color proxy: $T=-0.98\sigma$, $E=-1.34\sigma$, clean $B=+1.07\sigma$, $\kappa=+0.97\sigma$ | **Null static-proxy correlation** ($|r|<0.003$ in $\kappa$, not a model-independent coupling bound) |

### Honest Bottom Line
- **Theory:** Phenomenological measurement-dependent reweighting on 3D Goldstone samples (`PHYS-36B`/`37`) reproduces singlet correlations inside NPA $Q_1$ with $I(X;Y)=0$, **but** still inserts $(a,b)$ into $w(\lambda\mid a,b)$ and uses an auxiliary (non-propagating) mediator $\chi$. Deriving $P(\lambda\mid a,b)$ from true covariant common-past dynamics remains open.
- **Nature:** Public lab (`NIST`) and sky (`Planck PR3/PR4` + `Quaia` + `Hutsemékers`) datasets show **zero** detectable signal on the tested 1-lag and static-proxy observables. Next empirical priorities are multi-delay NIST transition-response $R(\tau)$ (`10–500 us` + raw time tags) and cross-platform audits (ETH Zurich 2023, Hensen, Rosenfeld 2017).

---

## Repository Structure

- **[`paper/`](paper/README.md)** — LaTeX manuscript ([`asde_goldstone_superdeterminism_2026.tex`](paper/asde_goldstone_superdeterminism_2026.tex)) summarizing the full derivation, simulations, and empirical bounds.
- **[`research/phys/`](research/phys/README.md)** — Theoretical & PDE/SDE simulation outputs (`PHYS-09-08` through `PHYS-37`) + [`ASDE_SUPERDETERMINISM_SYNTHESIS_2026_12.md`](research/phys/ASDE_SUPERDETERMINISM_SYNTHESIS_2026_12.md).
- **[`research/phase5/reports/`](research/phase5/reports/README.md)** — Empirical dataset audits (NIST, Hensen, Planck PR3/PR4, Quaia, Valentini) and Neon PostgreSQL inventory (`PHYS-04E`).
- **[`notebooks/`](notebooks/README.md)** — Clean, standalone Colab notebook ([`ASDE_Colab_Resume_2026.ipynb`](notebooks/ASDE_Colab_Resume_2026.ipynb)) to reproduce `PHYS-36B` and Planck PR4 Lensing $\times$ Quaia checks in minutes.
- **`asde/`** — Multi-agent orchestration engine (`director.py`, `agents/`, `verification/`, `science/`) used for Phase 6 synthesis runs.
- **[`docs/phase5_audit/`](docs/phase5_audit/README.md)** — Phase 5 audit documentation and conclusions.
- **`checkpoints/` & `artifacts/`** — Preserved runtime snapshots and intermediate artifacts.

---

## Quick Reproduction in Google Colab

Open the lightweight resume notebook directly in Colab (runs `PHYS-36B` in ~10 seconds with `numpy` + `scipy` only):  
https://colab.research.google.com/github/Prashantkumariitd/ASDE/blob/main/notebooks/ASDE_Colab_Resume_2026.ipynb
