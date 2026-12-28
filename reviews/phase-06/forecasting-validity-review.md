# Forecasting validity review

Independent reviewer `p06_data`, 2026-12-07. The forecasting and probabilistic modules were implemented by `p06_forecast`. This review covers the candidate code, protocol, deterministic price and probabilistic fixtures, and their boundary behavior. It records no empirical validation.

## Findings and disposition

| Finding | Severity | Independent recheck |
|---|---|---|
| An unusable new revision could leave a superseded earlier value visible because quality was screened before ranking. | Major, resolved | The selector first ranks the vintages whose clocks qualify and then checks the selected quality. A synthetic price was unavailable five minutes before known first receipt, selected at the next tested eligible origin, and blocked after a missing revision became available. |
| Rolling folds originally used the issue time as delivery start. | Major, resolved | The optional elapsed lead now separates the clocks. In a separate 12-hour lead probe, the common frozen fit cutoff was 2025-01-06 12:00 UTC. The first test delivery started 2025-01-07 00:00 UTC and the second started 2025-01-08 00:00 UTC. No test deliveries entered the fit windows. |
| Joint paths accepted descending delivery coordinates despite their ordered interpretation. | Minor, resolved | A reversed pair now raises a coordinate-order error. Different series can share a delivery start when their complete keys remain distinct. |

The locked environment ran all 15 forecasting tests successfully. They exercise observed-price lags, late correction and availability clocks, a purported observation from a future auction interval, reanalysis exclusion, issue and member matching, mature training labels, expanding and sliding folds, pre-delivery origin, negative and zero prices, quantile loss and scenario probabilities.

## Independent numerical checks

- Parsing the calibrated CSV with the standard library and filtering by completion, publication and receipt selected revision `r0` for all three slots. The selected forecasts were 54, 55 and 59 EUR/MWh. Observed-minus-forecast errors were 8, −7 and 0 EUR/MWh, giving MAE 5 EUR/MWh, RMSE about 6.1373 EUR/MWh and bias 1/3 EUR/MWh. The synthetic revision at 500 EUR/MWh was published after issuance and did not enter the calculation.
- The probability fixture gives empirical coverage of 0.50 for width 2 EUR/MWh and 1.00 for width 20 EUR/MWh, against a nominal 0.75. Its quantile values decrease from level 0.5 to 0.9. Its paired two-interval scenario sets have equal marginals and different trajectory sums.

The reference library demonstrates clock checks and bounded evaluations. Operational acceptance still requires archived provider receipt evidence and variant-specific timing. A model review must verify that selected validation data, actual labels, preprocessing and tuning artifacts were all eligible before the earliest test issuance. A delivery-based validation-window end does not prove that the selected labels had matured. Pointwise scores require explicit matched keys and coverage before the arrays are passed to the scoring functions. See the [forecast experiment protocol](../../FORECAST_PROTOCOL.md).
