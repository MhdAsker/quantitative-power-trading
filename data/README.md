# Laboratory data

The [dataset register](../research/dataset-register.yaml) tracks sources, access and use rights. The [data policy](../DATA_POLICY.md) governs intake and provenance. The [schema](../DATA_SCHEMA.yaml) defines normalized interval records.

| Location | Role |
|---|---|
| `data/synthetic/` | Transparent, deterministic teaching fixtures. See each dataset manifest for its generator, declared inputs and checksum. |
| `data/manifests/` | Versioned provenance for fixtures and future authorized acquisitions. Store filenames and checksums without secrets or private contract information. |
| `data/raw/` | Ignored provider payloads. Create locally when an acquisition has been authorized. |
| `data/processed/` | Ignored transformations of local raw inputs. Publish separately only after rights and scientific replay checks. |
| `data/samples/` | Future small permitted extracts, created only when the exact series licence and attribution are verified. |

Routine tests use local fixtures and an injected transport. The laboratory has source documentation for real datasets and no staged live historical payloads. Test a new provider integration separately once access, coverage, applicable terms and an original fixture have been verified.
