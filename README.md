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
| **Pure Quartic 3+1D** (`PHYS-36B`) | Removed $\tanh$ clamp ($g_2=0$) | $g_1\in[2.0, 2.3]$: $3.67\%$ RMS, $\mathrm{CHSH}=2.81801$, $\delta^*=+2.97\times 10^{-3}$ | **Feasible** without artificial clamping |
| **Mediator-Derived Action** (`PHYS-37`) | Integrated out heavy scalar mediator $\chi$ ($\mathcal{L}_{\mathrm{med}}$, incl. $\alpha_1^2 u^2$ self-term) | $\alpha_1=0.5,\,\alpha_2=4.40$: $3.69\%$ RMS, $\mathrm{CHSH}=2.81424$, $\delta^*=+4.30\times 10^{-3}$ | **Constructive proof** from a single mediator action |
| **NIST Lab Audits** (`19_45`, `02_54`) | ~386M trials: $I(X;Y)$, Eberhard $J$, and $10\,\mu\text{s}$ setting-switch memory | $02\_54$: $J=+1.39\times 10^{-5}$ ($+3.45\sigma$); $J_{\mathrm{same}}-J_{\mathrm{flip}}=-0.85\sigma$ | **No $\ge 10\,\mu\text{s}$ switching memory** in $J$ |
| **Valentini Low-$\ell$ Test** | Planck 2018 PR3 ($\ell=2\text{--}30$) vs. suppression scale $k_Q$ | $k_Q=10^{-3}\,\mathrm{Mpc}^{-1}$: $\Delta\chi^2=+40.28$; $k_Q=2\times 10^{-4}$: $\Delta\chi^2=-1.69$ | $k_Q \ge 10^{-3}\,\mathrm{Mpc}^{-1}$ **excluded** |
| **Planck $\times$ Quaia Quasars** | Static color bit $X=(\mathrm{BP}-\mathrm{RP}>\mathrm{med})$ vs. SMICA $T,E,B$ & PR4 $\kappa$ | $\kappa$ density control: **$+14.28\sigma$**; color bit: $T=-0.98\sigma$, $E=-1.34\sigma$, clean $B=+1.07\sigma$, $\kappa=+0.97\sigma$ | **$<0.3\%$ linear coupling** (95% CL) to static colors |

### Honest Bottom Line
- **Theory:** A local, causal-past 3+1D Goldstone + mediator field **can** mimic quantum singlet correlations inside NPA $Q_1$ with $I(X;Y)=0$.
- **Nature:** Public lab (`NIST`) and sky (`Planck PR3/PR4` + `Quaia`) datasets show **zero** detectable common-cause signal. Any viable physical field must either relax faster than $10\,\mu\text{s}$ (lab-scale) or couple below $\sim 0.3\%$ cosmically (requiring $\ge 6{,}504$ CMB-S4 patches or raw time-tagged Cosmic Bell photon bitstreams).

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
