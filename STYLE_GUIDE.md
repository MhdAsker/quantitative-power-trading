# Textbook style guide

## Editorial voice

Write as a rigorous teacher addressing a technically capable reader. Explain the economic or operational reason for a technique before its mechanics and carry the argument through to its implications. Apply the [authorial voice standard](AUTHORIAL_VOICE.md) to paragraphs, transitions, research synthesis and editing.

## Section architecture

A manuscript section is the unit corresponding to a canonical lesson ID. Use the [manuscript architecture](MANUSCRIPT_ARCHITECTURE.md) for heading and reference conventions, the [teaching methodology](TEACHING_METHODOLOGY.md) to plan its argument, and the [learning objectives](LEARNING_OBJECTIVES.md) to plan its assessments.

Each section begins with:

1. a short statement of the problem and why it matters;
2. two to five observable learning objectives;
3. prerequisites using canonical section IDs.

Develop the argument using the teaching sequence. End with a consequence, exercise or diagnostic question proportionate to the material. Reserve synthesis for connections the body has yet to make.

## Originality

Synthesize evidence in original structure and language. Never imitate the sequence, examples, or wording of a single source. Quotations are exceptional, short, exact, and cited with a locator. A citation does not license close paraphrase.

## Claims and evidence

- State definitions before using technical terms.
- Separate rule, observation, model assumption, empirical result, and author interpretation.
- Qualify jurisdiction and effective date for market facts.
- Give units with quantities and define price bases, signs, intervals, and currencies.
- Do not turn a worked example into an empirical claim. Label synthetic numbers as illustrative.
- Use “causes” only with an identified causal design or physical identity; otherwise use association language.
- Avoid universal claims from one market, period, asset, or dataset.

## Mathematics

Introduce every symbol in prose near its first use and use `NOTATION.md` as the canonical register. Display equations only when they carry reasoning. Number equations that are referenced later. Follow a derivation with interpretation, units, assumptions, and failure cases.

Use bold lowercase for vectors, bold uppercase for matrices, calligraphic uppercase for sets, and plain italic for scalars. Expectations and probabilities use `\mathbb{E}` and `\mathbb{P}`. Do not use the same symbol for a random variable and its realization without stating the convention.

## Code and data examples

Apply the [code policy](CODE_POLICY.md) for snippet length, companion links, fixtures and benchmarks. Apply the [mathematical standards](MATHEMATICAL_STANDARDS.md) for derivation and interpretation.

Code serves the argument; it is not a substitute for explanation. Examples must be deterministic where possible, use explicit seeds, name units and time zones, and avoid hidden global state. Show the smallest complete fragment that exposes the principle, with production caveats in prose.

Generate computed tables and figures from committed code. Apply the [figure style guide](FIGURE_STYLE_GUIDE.md) and [table style guide](TABLE_STYLE_GUIDE.md) to units, provenance, labels and accessible presentation.

## Market terminology

Use official terms first, followed by an abbreviation in parentheses. Preserve German terms where translation could hide a legal or operational distinction, and give the English explanation on first use. Do not casually equate exchange price, index, clearing price, imbalance price, and settlement price.

Write delivery intervals as half-open ranges `[start, end)` unless an official source defines otherwise. Store and compute in UTC; display local market time only with an explicit time zone and DST handling.

## Cross-references and citations

Use Quarto/Pandoc cross-references rather than “above” or “below.” Cite the source supporting the precise claim, near the claim. Prefer `Author (year)` narrative citations only when authorship matters; otherwise use parenthetical citations. Page or article locators are required for close claims from long legal or technical documents.

## Usage conventions

- Use International English spelling consistently in manuscript prose.
- Use sentence case for headings and captions.
- Define acronyms on first use in each chapter; avoid acronym density.
- Use an en dash for numeric ranges and a true minus sign in mathematics.
- Use ISO 8601 dates (`YYYY-MM-DD`) in technical contexts.
- Use nonbreaking ties where rendering needs them (for example, `50 MW`).
- Prefer “forecast” to “prediction” when the target is future market or system state.
- Distinguish a model's forecast horizon from its lead time and issue time.
- Avoid “obviously,” “simply,” “clearly,” “just,” and “easy.”

## Callouts

Use callouts sparingly. Give each a descriptive heading and choose the least visually emphatic format that communicates its purpose.

| Element | Use | Quarto class |
|---|---|---|
| Definition | Formal introduction of a canonical term | `.callout-note` |
| Worked example | A complete chain of calculation and interpretation | `.callout-note` |
| Trading insight | A specific decision, information constraint or exposure | `.callout-tip` |
| Modelling assumption | A condition that controls the result | `.callout-note` |
| Common error | A misconception with an identifiable consequence | `.callout-warning` |
| Research note | A study or methodological debate that advances the argument | `.callout-note` |
| Market rule | A dated statement scoped to the governing authority | `.callout-note` |
| Implementation note | A material computational detail | `.callout-note` |
| Exercise | Practice aligned with an observable objective | `.callout-tip` |

Use ordinary paragraphs for short definitions and exercises whenever a box adds little. Link market rules to their [versioned record](MARKET_RULES.md). Preserve accessible headings and stable anchors in [manuscript architecture](MANUSCRIPT_ARCHITECTURE.md).

## Review standard

An editor should be able to answer: What is the claim? What supports it? What assumptions make it true? When and where does it apply? How does it connect to the reader's prior knowledge? What would falsify or limit it? If any answer is hidden, revise.

