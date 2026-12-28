# Gneiting and Raftery (2007) · Proper scoring and predictive distribution evaluation

- Source record: `SRC-0203` / `gneiting_raftery2007_scoring`
- Inspection: 2026-12-01, author-hosted journal-format paper, Journal of the American Statistical Association 102(477), 359–378. [Article](https://sites.stat.washington.edu/raftery/Research/PDF/Gneiting2007jasa.pdf)
- Candidate lesson uses: P08.C02.L01–L02 and P08.C02.L04.

## Question and theory

The paper studies rules for evaluating a forecast stated as a distribution. A scoring rule is proper when the forecaster maximizes expected score under the true distribution by reporting that distribution. Strict propriety additionally requires uniqueness in the forecast class. The authors use a larger-is-better score convention. For implementations written as losses, reverse the sign and minimize consistently. The statements are about expected score under stated conditions, so a proper score does not guarantee that a given submitted forecast is calibrated. See §2.1.

The continuous ranked probability score in §4.2 compares a predictive CDF with the threshold step function induced by the observed value. The absolute-value expectation representation in that section offers an implementable form for samples when the relevant moments exist. Multivariate energy scores generalize this construction, with dimensional norms and moment conditions specified by the score. See §§4.2–4.3. Confirm the moment conditions and sign when turning the representation into code.

## Empirical relevance and limits

This is a theory and methodology source, not a German power market forecast comparison. A lower mean marginal CRPS across 96 settlements says how the interval distributions score. By itself it does not certify day-curve dependence, temporal placement of spikes or the distribution of battery margin. A joint forecast and joint observed outcome are needed to score path dependence. Report calibration by price regime or hour alongside the selected aggregate score. Commercial value requires an independent decision rule and realized or explicitly simulated costs.

## Proposed teaching check

Use two small discrete forecast distributions and one observed price. Compute the CDF step-function integral by hand and verify the equivalent discrete expectation form. Then compare two plausible price path ensembles with identical marginals but different ordering or pairing. Show that a marginal score cannot distinguish the pairings. Retain the joint vector in replay and report the decision consequences separately.
