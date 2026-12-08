# Theoretical & Simulation Track (`PHYS-09-08` to `PHYS-37`)

This folder records the step-by-step computational progression testing whether a local causal-past field can reproduce quantum Bell correlations without faster-than-light signalling or ad-hoc per-angle tuning.

## Progression Summary

1. **NPA $Q_1$ & Causal-Cone Obstructions (`PHYS-09-08` to `PHYS-16`):**
   - `phys09_08_q1_psd_margin_audit.json`: Dual-solver SDP audit proving $d \le 2.0$ Gaussian toy tables are strictly $Q_1$-infeasible even when $\mathrm{CHSH} < 2\sqrt{2}$.
   - `phys10`–`phys13`: A single shared scalar field forces setting–setting mutual information $I(X;Y) \ge 6.75\times 10^{-3}$ bits (falsified by NIST). Switching to two independent fields $(\phi_1, \phi_2)$ eliminates $I(X;Y) = 0$.
   - `phys14`–`phys16`: Fixed rotationally invariant detector laws on uniform $\boldsymbol{\lambda}$ remain classically bounded ($\mathrm{CHSH} \le 2$).

2. **Source-Emission Coupling & Mexican-Hat Stabilization (`PHYS-17` to `PHYS-35`):**
   - `phys17`–`phys27`: Moving the interaction to source emission $V(\boldsymbol{\lambda}; \mathbf{E}_1, \mathbf{E}_2)$ reaches $\mathrm{CHSH}=2.8284$ in the ideal limit.
   - `phys30`–`phys31c`: Unstabilized Gaussian amplitudes blow up ($\mathrm{CHSH}=3.996$, $Q_1$-infeasible). Mexican-hat stabilization ($\lambda_{\mathrm{MH}}=20\text{--}50$) in a 1+1D Klein–Gordon PDE recovers $2.34\%$ RMS, $\mathrm{CHSH}=2.80345$, $Q_1\,\delta^*=+8.83\times 10^{-3}$.
   - `phys34`–`phys35`: 3+1D PDE + pure forward-in-time Langevin SDE on $S^2$ yields $3.65\%$ RMS, $\mathrm{CHSH}=2.70821$, $Q_1\,\delta^*=+4.19\times 10^{-2}$.

3. **Removing $\tanh$ & Algebraic Mediator Tests (`PHYS-36B` to `PHYS-37`):**
   - `phys36b_pure_quartic_3d.json`: Phenomenological bilinear-in-$\lambda$ reweighting ($w \propto \exp[g_1(a\cdot b)(a\cdot\lambda)(b\cdot\lambda)]$, $g_2=0$, no $\tanh$). At $g_1\in[2.0, 2.3]$, achieves $3.67\%\text{--}4.28\%$ ($12\times 12$ angular-grid RMS) and $\mathrm{CHSH}=2.71892\text{--}2.81801$ inside $Q_1$. Note: $w(\lambda\mid a,b)$ inserts $(a,b)$ phenomenologically and does not yet derive $P(\lambda\mid a,b)$ from causal-past propagation.
   - `phys37_mediator_action_3d.json`: Eliminates an algebraic auxiliary field $\chi$ ($\mathcal{L}_{\mathrm{med}}=\chi J - \frac{1}{2}\chi^2$, without a $\partial_\mu\chi\,\partial^\mu\chi$ kinetic term), yielding the $\alpha_1^2 u^2$ quartic-in-$\lambda$ self-term. At $\alpha_1=0.5,\,\alpha_2=4.40$, achieves $3.69\%$ ($12\times 12$ grid RMS), $\mathrm{CHSH}=2.81424$, and $Q_1\,\delta^*=+4.296\times 10^{-3}$. Deriving this from a propagating covariant mediator remains an open target.

4. **True Causal-Past Symplectic Propagation (`PHYS-38`):**
   - `phys38_causal_symplectic_kg.json`: Eliminates future-setting insertion completely. Two independent Goldstone fields $(\mathbf{E}_1, \mathbf{E}_2)$ evolve via energy-conserving Velocity-Verlet Klein–Gordon dynamics ($|\Delta H/H|=1.23\times 10^{-3}$, zero damping/noise). Source $S$ sees only local fields at $(0, t_S)$ while Alice and Bob read forward-propagated phases at $(\pm d_{\mathrm{sep}}, t_M)$. Produces exact machine-precision no-signalling ($\mathrm{NS}_{\max}\le 5.55\times 10^{-17}$), certified $Q_1$ feasibility (`CLARABEL`), and natural causal decay with separation: $\mathrm{CHSH}=2.79945$ ($d_{\mathrm{sep}}=0.5$) $\to 2.34895$ ($1.0$) $\to 2.03106$ ($2.0$) $\to 1.88317$ ($4.0$).

See [`ASDE_SUPERDETERMINISM_SYNTHESIS_2026_12.md`](ASDE_SUPERDETERMINISM_SYNTHESIS_2026_12.md) for the consolidated synthesis note.
