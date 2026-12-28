# Lago et al. (2021) · Day-ahead price forecasting benchmark

- Source record: `SRC-0201` / `lago2021_epf`
- Inspection: 2026-12-01, final article in the TU Delft repository, Applied Energy 293, 116983. This note paraphrases selected sections and does not report a replication. [Article](https://repository.tudelft.nl/file/File_c22296e2-2016-441e-b28c-66ff6afba4de)
- Candidate lesson uses: P04.C03.L04, P06.C03.L04, P06.C04.L04, P07.C01.L03 and P13.C03.L01.

## Research problem and contribution

The authors compare strong statistical and neural models under a shared electricity price benchmark and set out guidance for experimental comparison. The paper tackles three recurring weaknesses: short or non-comparable test sets, weak comparator models and underreported tuning or evaluation protocols. The toolbox supports replication planning, but a new replication still requires an identified data distribution, environment and rerun. See §§1 and 5–7.

## Data and design

The tested task is next-day **hourly** spot price forecasting across Nord Pool, PJM and the French, Belgian and German EPEX data sets. The historical EPEX-DE series runs from 9 January 2012 through 31 December 2017, with tests from 4 January 2016 through 31 December 2017. Its fundamentals include Amprion zonal day-ahead load forecasts and aggregate wind and solar generation forecasts from Amprion, TenneT and 50Hertz. Those names describe the study inputs, not an all-zone coverage claim for the German series. The study distinguishes daily recalibration from ex-ante neural feature and hyperparameter tuning. See §3.6, Table 1 and §§4.1–4.3.

## Method and assessment

LEAR uses an autoregressive model with exogenous drivers and an L1 penalty. The paper describes an inverse hyperbolic sine transformation after scaling prices with training-sample location and scale. LEAR uses windows of 56, 84, 1,092 and 1,456 days. The neural comparator uses a DNN with ex-ante selection of inputs and hyperparameters. The ensemble rows average model forecasts. The authors report MAE, relative MAE, RMSE and percentage measures. Their relative MAE divides a model's absolute error by that of a naive forecast on the **same test sample**. Separate comparisons use Diebold–Mariano and Giacomini–White tests. See §4.2, Eq. (2), §5.4, Eq. (10), §5.5 and Tables 2–3.

## Results and limitations

Table 3 reports EPEX-DE rMAE of 0.374 for the DNN ensemble and 0.433 for the LEAR ensemble. In this experiment, the DNN ensemble generally gave lower errors, while the timing comparisons show materially cheaper LEAR recalibration on the authors' machine. These results belong to the stated data, models and comparison protocol. The statistical comparisons do not support a universal ranking. See §6.1.2, Table 3, §6.2 and Table 4.

The article describes nominal day-ahead inputs but does not establish feature-by-feature first-receipt or label-maturity logs for the current exercise. The historical German data end before the 2018 bidding-zone split and the 2025 SDAC quarter-hour change. Native product, zone and decision-time evidence need separate checking before any later-period transfer claim. Forecast error does not establish achievable fill, imbalance cost or realized return. The article's CC BY licence does not independently settle rights for underlying exchange or derived data.

## Textbook use

Start with a seasonal naive baseline, one small chronological LEAR fit and a one-origin comparison. Train any scaler only on eligible rows. Show why out-of-sample, same-row denominator matching matters for relative MAE. Compare elapsed compute budget separately. Keep the historical benchmark and a synthetic clock-and-revision test separate until genuinely timestamped field evidence is available.
