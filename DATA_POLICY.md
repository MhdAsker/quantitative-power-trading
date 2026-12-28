# Energy data policy

The [dataset register](research/dataset-register.yaml) separates source discovery, documentation inspection and verified access to a specific artifact. The [data licensing policy](DATA_LICENSING_POLICY.md) controls redistribution. Record exact dataset version, owner, applicable legal terms, intended use and attribution before retaining or sharing a provider payload. Rights for a metadata page or a paper may differ from rights for its underlying series.

## Intake and provenance

1. Define provider, series identifier, market, bidding zone or oriented border, native resolution, version, time basis, expected quality and intended decision. Use the date-matched [market rules register](MARKET_RULES.md) for rule-specific data. Pin the version or preserve the series as pending.
2. Resolve access and data-use terms independently. Supply credentials at runtime using the documented environment template. Redact tokens and contractual parameters from requests logged as provenance. The fetch adapter owns authorization, HTTP status, response validation, timeouts and provider-specific parsing.
3. Keep the original payload in the ignored raw area. Capture literal bytes with an explicit UTC retrieval time and content SHA-256. A digest identifies bytes. A capture event records when and how those bytes were obtained. The library accepts an opaque request and never writes its representation to disk. Raw snapshot publication requires a local filesystem that supports hard links and fails if it cannot preserve the immutable address.
4. Materialize typed [canonical intervals](DATA_SCHEMA.yaml) as UTF-8 CSV for hand inspection or typed UTC Parquet for analysis. Record input hashes, transformation, units, clock interpretation, output hashes, missingness and software versions in the dataset manifest. Preserve original bytes to support correction and replay.
5. Check native interval sequence, duplicate revisions, conflicting overlaps and expected coverage. Leave missing, suspected and revised values distinguishable. Archive coverage asks whether any supplied usable vintage exists. To test operational or latest coverage, select the appropriate vintage at each interval first. Use a typed and recorded transformation to impute or aggregate downstream.

## Clocks and product versions

Computations use half-open UTC delivery intervals and elapsed duration. The local delivery day begins at local midnight and ends at the next local midnight. Enumerate its UTC intervals before converting to display labels. In Berlin, hourly spring and autumn transition days contain 23 and 25 intervals, respectively. Their quarter-hour grids contain 92 and 100. Repeated local wall times require the provider offset or explicit fold. Reject nonexistent wall times and naive canonical timestamps.

Delivery, event observation, forecast issuance, publication, qualifying availability, retrieval and decision each have separate columns. A day-ahead clearing price can become observable before delivery. A complete metered average represents an elapsed physical interval. The adapter documents that meaning. Preserve missing publication and receipt clocks as null. Apply the [forecast protocol](FORECAST_PROTOCOL.md) to decide whether a record belongs in an earlier decision.

Retain the product version across regime changes. Historical hourly clearing, a native quarter-hour product and an hourly statistic derived from quarter-hour observations keep distinct product identities. An identical numeric unit cannot make those series interchangeable. For borders, use a named direction and separate physical flow, scheduled exchange, offered capacity and net position. Declare the desk's physical and commercial signs at ingestion.

## Quality and quantitative use

Normalize unit magnitudes by a declared conversion. Changes of dimension require a separate calculation with the right physical or economic weight. Convert power to energy over each elapsed interval before summing. The reporting grid never authorizes interpolation or a missing-value fill. Report gaps and retain evidence of revisions at the native frequency. Maintain separate versions for weather observations, reanalysis, archived operational vintages and ensemble products.

Local calibration uses repository-authored deterministic data. These fixtures illustrate algorithms and constraints. The repository's intended public licence still requires the author's decision. Physical and commercial evidence from real assets requires separate rights and matched operational data.
