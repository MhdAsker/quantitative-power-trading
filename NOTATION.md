# Mathematical notation

This register is canonical. Review it and the [notation code map](NOTATION_CODE_MAP.yaml) before drafting. Section plans may reserve additional symbols. Reconcile symbol, meaning, role, units, sign, index set and Python mapping before section approval. Subscripts should be descriptive when a single letter would collide.

## Conventions

| Form | Meaning | Example |
|---|---|---|
| italic lowercase | scalar or scalar realization | `p_t` |
| bold lowercase | vector | `\mathbf{x}_t` |
| bold uppercase | matrix | `\mathbf{X}` |
| calligraphic uppercase | set or index set | `\mathcal{T}` |
| uppercase italic | random variable when distinction matters | `Y_t` |
| hat | estimate or point forecast | `\hat{y}_{t\mid \tau}` |
| tilde | scenario realization or transformed value, defined locally | `\tilde{p}_{t,s}` |
| superscript | label, technology, zone, or scenario—not exponent unless numeric | `p_t^{\mathrm{DA}}` |

Use SI conventions. Power is MW and interval energy is MWh. Prices state currency, denominator and settlement basis. Money amounts specify nominal or real basis when time comparisons matter. Code uses unit suffixes where they avert ambiguity. Fractions use names such as `charge_efficiency_fraction`. Values expressed on a 0–100 scale use `_percent`.

## Indices and sets

| Symbol | Meaning |
|---|---|
| `t \in \mathcal{T}` | delivery interval index, with interval `[d_t,d_{t+1})` |
| `\tau` | forecast origin or decision issue time as identified by the task |
| `h` | forecast horizon in elapsed time or a lead index, declared at first use |
| `d_t,d_{t+1}` | UTC interval boundaries in computation. For display, state time zone and how repeated local times are distinguished. |
| `\tau^{\mathrm{pub}},\tau^{\mathrm{avail}}` | source publication time and operational availability time |
| `s \in \mathcal{S}` | scenario |
| `i,j \in \mathcal{N}` | network node or zone |
| `\ell \in \mathcal{L}` | transmission element or border |
| `g \in \mathcal{G}` | generating unit or technology |
| `a \in \mathcal{A}` | asset |
| `m \in \mathcal{M}` | market or product |

## System and market quantities

| Symbol | Meaning | Typical unit/sign |
|---|---|---|
| `P_{a,t}` | asset power | MW; injection positive unless stated |
| `E_{a,t}` | interval energy | MWh |
| `\Delta t_t` | elapsed duration of interval `t` | h |
| `D_t` | demand/load | MW |
| `R_t` | variable renewable production | MW |
| `L_t^{\mathrm{res}} = D_t-R_t` | residual load | MW |
| `A_{g,t}` | available capacity | MW |
| `F_{\ell,t}` | power flow | MW; reference direction defined |
| `\bar F_\ell` | flow limit | MW |
| `p_t^m` | price in market `m` | EUR/MWh |
| `q_t^m` | signed traded energy | MWh, purchase positive and sale negative |
| `Q_t^m` | signed traded average power or contracted capacity | MW, with product and convention stated |
| `b_t^m` | submitted bid quantity/curve object | defined locally |
| `x_t` | net commercial position | MWh, long positive |
| `\Pi_t` | profit and loss under a stated marking basis | EUR, gain positive |
| `\mathcal{L}^{\mathrm{fin}}_s` | financial loss in scenario `s`, e.g. `-\Pi_s` on a fixed horizon | EUR, adverse outcomes positive |
| `\delta_t` | imbalance volume | MWh; sign defined with settlement rule |
| `c(\cdot)` | cost function | EUR or EUR/MWh as defined |

Always state whether a market quantity denotes power capacity or interval energy. Never infer this only from a venue's screen label.

At the book's commercial boundary a long position grows through a purchase. A signed trade contributes cash flow `-p_t^m q_t^m` before fees on that basis. At a physical asset boundary, injection to the grid is positive and withdrawal negative. Net import is positive into the study zone and net export negative on that same axis. An oriented border flow uses its named origin-to-destination direction. Exchange and settlement signs follow the controlling source and must be mapped explicitly before combining ledgers.

## Forecasting

| Symbol | Meaning |
|---|---|
| `y_t` | observed target for delivery interval `t` |
| `\mathcal{I}_\tau` | information available at issue time `\tau` |
| `\hat y_{t\mid\tau}` | point forecast of `y_t` issued at `\tau` |
| `F_{t\mid\tau}(y)` | conditional predictive CDF |
| `\tilde y_{t,s\mid\tau}` | joint scenario value for delivery `t`, scenario `s` and forecast origin `\tau` |
| `\hat q_{\alpha,t\mid\tau}` | predictive quantile at level `\alpha` |
| `\varepsilon_{t\mid\tau}=y_t-\hat y_{t\mid\tau}` | forecast error |
| `\ell(y,\hat y)` | point forecast loss |
| `S(F,y)` | proper scoring rule |
| `\mathbf{x}_{t\mid\tau}` | feature vector available at `\tau` for target `t` |

## Probability and statistics

| Symbol | Meaning |
|---|---|
| `\mathbb{P}(A)` | probability of event `A` |
| `\mathbb{E}[X]` | expectation |
| `\operatorname{Var}(X)` | variance |
| `\operatorname{Cov}(X,Y)` | covariance |
| `\theta`, `\hat\theta` | parameter and estimate |
| `\boldsymbol{\beta},\beta_j` | regression coefficient vector and component |
| `\sigma` | standard deviation or scale, defined locally |
| `\alpha` | probability/quantile level |

## Optimization

| Symbol | Meaning |
|---|---|
| `\mathbf{z}` | generic decision vector |
| `f(\mathbf{z})` | objective function |
| `g_k(\mathbf{z})\le 0` | inequality constraint |
| `h_k(\mathbf{z})=0` | equality constraint |
| `\lambda_k` | dual variable/shadow price |
| `u_{g,t}\in\{0,1\}` | commitment state |
| `e_{a,t}` | stored battery energy at the start of interval `t`, MWh |
| `\mathrm{SOC}_{a,t}=e_{a,t}/\bar e_a^{\mathrm{use}}` | fractional state of charge on a declared usable capacity basis |
| `P^{\mathrm{ch}}_{a,t},P^{\mathrm{dis}}_{a,t}` | nonnegative grid-side charge and discharge powers, MW |
| `\bar e_a^{\mathrm{use}},\bar e_a^{\mathrm{nom}}` | usable and nominal battery energy capacities, MWh |
| `\bar P_a^{\mathrm{ch}},\bar P_a^{\mathrm{dis}}` | charge and discharge power limits, MW |
| `\eta^{\mathrm{ch}},\eta^{\mathrm{dis}}` | charge/discharge efficiency |
| `D_t^{\mathrm{ind}},D_t^{\mathrm{base}}` | realized or scheduled industrial demand and the declared baseline, MW |
| `\Delta D_t^{\mathrm{shift}}` | signed change to industrial demand, MW, positive when shifted into an interval |
| `\mathbf{b},\bar z_k` | constraint right-hand side and scalar decision bound, each with its own units |
| `\pi_s` | scenario probability |
| `\operatorname{CVaR}_\alpha` | expected shortfall of a loss at quantile level `\alpha`, using the quantile integral convention |

The grid sees net battery injection `P^{\mathrm{dis}}_{a,t}-P^{\mathrm{ch}}_{a,t}`. With fixed interval powers and no auxiliary losses, the stored-energy change is `(\eta^{\mathrm{ch}}P^{\mathrm{ch}}_{a,t}-P^{\mathrm{dis}}_{a,t}/\eta^{\mathrm{dis}})\Delta t_t`. A pure industrial shift preserves total process energy over the declared horizon. Curtailment and rebound are separate mechanisms.

## Reserved collisions

Give the loss or score orientation when comparing values. Describe the path or matrix axes before indexing code.

`P` denotes power, lowercase `p` denotes price, and `\mathbb{P}` denotes probability. `E` denotes energy and `\mathbb{E}` denotes expectation. Use an explicit quantile subscript `\alpha` with `\hat q`. Physical flow uses `F_{\ell,t}` and a forecast distribution uses the function `F_{t\mid\tau}(\cdot)`. Keep the meanings separate within a derivation. Use `t` for delivery and `\tau` for issue time.

