# Phase 0 infrastructure research record

**Verified:** 2026-11-28

## Codex repository conventions

- OpenAI describes a skill as a directory containing a `SKILL.md` manifest with name, description, instructions, and optional scripts, references, templates, or assets: [OpenAI Skills documentation](https://developers.openai.com/api/docs/guides/tools-skills).
- OpenAI's open-source maintenance guidance uses repository policy in `AGENTS.md` and repo-local skills in `.agents/skills/`: [Using skills to accelerate OSS maintenance](https://developers.openai.com/blog/skills-agents-sdk).
- The installed official `skill-creator` guidance was used to initialize and validate each repository skill. It requires concise discovery metadata, progressive disclosure, and `quick_validate.py` validation.

Implementation: one root `AGENTS.md`; eight focused skills under `.agents/skills/`; no duplicated reference bundles; generated `agents/openai.yaml` metadata retained.

## Quarto configuration

- Quarto book projects use `_quarto.yml`, require `index.qmd`, define ordered chapters under `book.chapters`, and can render HTML and PDF: [Creating a Book](https://quarto.org/docs/books/) and [Book Structure](https://quarto.org/docs/books/book-structure.html).
- Shared bibliography is configured with `bibliography`, and Pandoc citation syntax uses `[@key]`: [Citations](https://quarto.org/docs/authoring/footnotes-and-citations.html).
- Global project renders can use `execute.freeze`; `auto` recomputes when source changes: [Managing Execution](https://quarto.org/docs/projects/code-execution.html).

Implementation: HTML continuous target, KOMA-Script PDF release target, centralized `references/references.bib`, `freeze: auto`, execution errors fatal, and explicit chapter ordering. A checksum-verified portable Quarto 1.11.9 binary rendered the Phase 0 skeleton successfully on 2026-11-28.

## Market-source baseline

Only official ACER, EPEX SPOT, and German TSO transparency sources were used to seed `MARKET_RULES.md`. The register records inspection dates and review deadlines; it is not treated as a controlling source itself.

