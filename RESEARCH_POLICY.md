# Research and citation policy

## Purpose

Research must make every material claim auditable without laundering authority through secondary summaries. This policy governs source discovery, evidence capture, citation, and market-rule verification.

The [research library](research/README.md) maintains the source, claim, dataset and market registers. Use the [citation policy](CITATION_POLICY.md), [evidence policy](EVIDENCE_POLICY.md) and [data licensing policy](DATA_LICENSING_POLICY.md) when admitting records.

## Source hierarchy

Use the highest available tier appropriate to the claim:

1. **Governing primary sources:** EU and national legislation, court decisions, ACER/Bundesnetzagentur decisions, approved methodologies, binding exchange/TSO rules, and official contracts.
2. **Operational primary sources:** ENTSO-E and TSO documentation/data, NEMO and exchange specifications, clearing-house documents, official statistical agencies, and documented dataset providers.
3. **Scholarly primary research:** peer-reviewed articles, scholarly monographs, and openly documented working papers for current research where peer review is not yet available.
4. **Authoritative synthesis:** textbooks, review articles, regulator monitoring reports, and institutional technical reports.
5. **Discovery sources:** trade press, vendor posts, conference slides, general web pages, and encyclopedic summaries. These may lead to evidence but should not anchor a material rule or quantitative conclusion.

Use primary legal/operational documents for market mechanics and effective dates. Use scholarship for theory, methods, and empirical generalization. One cannot substitute silently for the other.

## Evidence packet

Start from the chapter's [research map](RESEARCH_MAP.md) and [source catalog](docs/RESEARCH_SOURCE_CATALOG.md). Record inspection depth, accessibility and claim-specific limits with `templates/research-note.md`. Candidate records do not authorize citations.

For case studies, classify each conclusion as synthetic illustration, retrospective association, prospective replay, or demonstrated realized outcome. A retrospective reconstruction must identify hindsight inputs. A prospective replay requires eligible feature and label vintages with datable arrival, a comparable baseline and a policy operating under dated market and physical constraints. A realized outcome requires reconciled records. Pin native resolution, zone/product, rule version, extraction and revision, timestamp semantics, exact rights and permitted redistribution in the fixture manifest. Choose a labelled synthetic substitute when a required archive or permission is unavailable.

Before drafting, create `editorial/sections/<SECTION-ID>/research-packet.md` from the template. For each planned material claim, record:

- claim ID and claim class;
- exact source and stable identifier;
- location within the source;
- short paraphrased evidence note (not copied prose);
- jurisdiction, market, data period, publication date, and effective date where relevant;
- limitations, conflicts, and retraction/correction checks;
- verification date and researcher identity.

Keep a source even when it contradicts the intended narrative. Record unresolved conflicts rather than averaging them away.

## Citation rules

- All cited works must exist in `references/references.bib`; all substantive entries must be cited or explicitly marked as background in an evidence packet.
- Prefer DOI, official document number, ISBN, or persistent URL. Record `urldate` for changeable web sources.
- Verify title, authorship/institution, year, venue, and identifier against the source itself or authoritative metadata.
- Never infer a DOI, page range, issue, or publication year from a search snippet.
- Cite the version consulted. For living web documents, archive a permitted snapshot or record a checksum when practical.
- Cite datasets and software as first-class research objects, including version and access date.
- Avoid citation clusters that do not map sources to claims. Avoid citing abstracts for details only present in the full text.
- Retractions, expressions of concern, major corrections, and superseded rules must be recorded.

## Market-source authority

Preferred official starting points include:

- EUR-Lex for EU law: <https://eur-lex.europa.eu/>
- ACER market rules and decisions: <https://www.acer.europa.eu/electricity/market-rules>
- ENTSO-E and its Transparency Platform: <https://www.entsoe.eu/> and <https://transparency.entsoe.eu/>
- Bundesnetzagentur decisions and market monitoring: <https://www.bundesnetzagentur.de/>
- German TSO transparency and balancing information: <https://www.netztransparenz.de/>
- EPEX SPOT rules and product documentation: <https://www.epexspot.com/>
- EEX contract specifications: <https://www.eex.com/>

An official landing page is not evidence for a detailed claim unless it states the detail. Link to the decision, rulebook, methodology, specification, or dataset field that does.

## Scholarly search and selection

Record the research question, dated queries, discovery systems actually used, inclusion and exclusion criteria, stable version and citation trail in `research/search-logs/`. Search by concepts as well as known titles. For recurring research queues, revisit forward and backward references and record discrepancies between abstracts, preprints and published versions. Assign a second reviewer before promoting a claim.

Search at least two relevant indexes when a literature claim matters, then use backward and forward citation tracing. Record search date, query family, inclusion criteria, and major exclusions. Do not select studies only because they support the planned conclusion. Prefer comparisons with credible baselines, out-of-sample evaluation, and transparent data protocols.

For empirical results, capture geography, market design, sample period, forecast origin, target, validation method, metrics, baselines, uncertainty, and conflicts of interest. Explain limits to transfer into contemporary Germany.

## Recency and freshness

- Verify market rules immediately before a section enters review.
- Review `MARKET_RULES.md` entries by their `next_review` date or sooner after a known rule change.
- For software, APIs, datasets, and product specifications, verify the current version when code or operational behavior depends on it.
- Older scholarship remains valid when foundational, but contemporary performance claims require evidence appropriate to the current market and data regime.

## Prohibited practices

Do not fabricate or autocomplete references; cite a source not inspected; copy a bibliography from another work without verification; cite a secondary summary as if it were the underlying study; treat a vendor benchmark as independent evidence; use personal CV information as content; or present unavailable proprietary evidence as reproducible research.

## Research stop conditions

Stop drafting a claim when the authoritative text cannot be accessed, sources materially conflict, the effective version is uncertain, licences prevent the intended use, or the evidence packet lacks the detail necessary for accurate paraphrase. Mark the claim `blocked` and escalate it to the managing editor.

