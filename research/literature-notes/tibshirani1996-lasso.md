# SRC-0003 · Tibshirani (1996), lasso formulation

**Version inspected** University-hosted copy of the published *Journal of the Royal Statistical Society: Series B* article. DOI 10.1111/j.2517-6161.1996.tb02080.x. **Scope** §2.1, equation (1), and §2.3. **Claim** CLM-0006, independently reviewed. [Journal copy](https://www2.stat.duke.edu/courses/Spring06/sta395/tibshirani.pdf)

The paper asks how to shrink and select linear regression variables within a single fit. Its displayed criterion chooses coefficients and an intercept to minimize squared residuals. The constraint bounds the sum of absolute slope coefficients and leaves the intercept free. Its example formulation standardizes predictors. The geometry discussion uses the shape of the feasible region to explain why an optimum can have zero coordinates.

The formulation supports the definition in P05.C04.L04 and helps explain LEAR in P06.C03.L04. A future lesson can compare two synthetic, standardized lag features and show why training-set scaling and tune-date eligibility matter. Keep the constrained objective separate from implementation coefficient conventions and select tuning only on admissible folds.

The classical regression setup stated near equation (1) does not by itself establish the distribution of forecast errors in overlapping electricity targets. The note records a mathematical formulation. It supplies no forecast scores, market sample or power-trading result.

**Revision trail** 2026-12-01 passage checked. 2026-12-02 standalone note and independent audit link recorded. [Forecasting review](../../reviews/phase-04/forecasting-research-audit.md)
