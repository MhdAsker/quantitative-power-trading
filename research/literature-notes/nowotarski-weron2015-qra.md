# Nowotarski and Weron (2015) · Quantile regression averaging

- Source record: `SRC-0204` / `nowotarski_weron2015_qra`
- Inspection: 2026-12-01, publisher HTML. The paper first appeared online in 2014, then in Computational Statistics 30, 791–803 in 2015. [Article](https://link.springer.com/article/10.1007/s00180-014-0523-0)
- Candidate lesson uses: P08.C01.L03 and P08.C02.L01.

## Research design and method

The study builds next-day prediction intervals for hourly PJM JCPL area prices. The observed sample spans 22 August 2010 to 14 January 2012. Its comparator set draws on spot-price and temperature models. The authors construct conditional price quantiles by using the individual models' **point forecasts** as regressors. Competing intervals use an ARX setup and other averaging schemes. Use only historical forecasts generated with eligible inputs when building the second-stage design. That operational restriction is a textbook integration requirement. The article confirms the conceptual estimator and finite benchmark, not a general availability guarantee. See §2, Fig. 1 and §3.3.

## Results and transfer limits

The paper compares interval widths and unconditional and conditional coverage for 50% and 90% targets on 114 evaluation days. QRA performs favourably in the authors' coverage comparisons. Several hours fail some tests, and first-order exceedance dependence is only one dependency diagnostic. By construction, hourly forecasts for the same day share an information set. Evaluation across those hours cannot be treated as independent marginal trials. See §4, Tables 1–2 and Fig. 2.

The authors' per-hour intervals do not define a coherent joint hourly scenario or current DE-LU performance. Teach quantile fitting, chronology and quantile-crossing checks before using conditional quantile intervals as a modelling input. Keep the date/market, coverage test and any claim of sharpness scoped to the article.

## Proposed teaching check

Fit the conditional median and one tail quantile from chronologically generated point predictions. Contrast the fitted conditional quantiles with a weighted average of given marginal quantiles and an ensemble empirical CDF. Explain why all three produce different objects.
