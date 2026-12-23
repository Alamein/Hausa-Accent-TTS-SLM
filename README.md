# Hausa Accent TTS-SLM

An open research codebase for investigating text-to-speech with controllable Hausa
variety and speaker conditioning. The repository currently contains a proposed
architecture, research and data protocols, and a small dataset-manifest validator.
It does **not** contain a trained model, audio corpus, or reported experimental
results.

## Research goal

Study whether a speech-language-model (SLM) TTS approach can produce natural,
intelligible Hausa speech while representing speaker and Hausa variety
responsibly. Treat variety labels as self-reported, consented metadata—not as
ethnicity or a proxy inferred from a voice. Do not claim a system is
"accent-preserving" or "good at Hausa" until the evaluation supports that claim.

## Proposed architecture

Text (orthographic baseline; phoneme/lexicon ablations) and optional variety and
speaker conditions feed a text-conditioned autoregressive model that predicts
discrete acoustic codec tokens. A codec decoder renders the tokens as audio.
Train and evaluate a clear unconditioned baseline before testing variety
conditioning. See [docs/architecture.md](docs/architecture.md) for the module
diagram, ablations, and open design decisions.

## Repository map

```text
hausa_tts/                 Python package and dataset tooling
  data/manifest.py         CSV schema, path safety, split-leakage checks
  cli.py                   Command-line interface
configs/                   Non-executable experiment planning template
data/
  metadata/                Empty manifest template; never commit recordings
  README.md                Dataset layout and collection guidance
docs/
  architecture.md          Proposed model and training stages
  data-governance.md       Consent, privacy, licensing, and retention
  evaluation.md            Baselines, metrics, and human evaluation
  paper-outline.md         Reproducible paper-writing checklist
  model-card-template.md   Template for a future trained checkpoint
tests/                     Offline unit tests
.github/                   CI and contribution templates
```

## Quick start

Requires Python 3.10 or newer. From the repository root:

```console
python -m pip install -e ".[dev]"
python -m unittest discover -s tests -v
hausa-tts validate-manifest --manifest data/metadata/manifest.csv --audio-root data
```

Copy `data/metadata/manifest.template.csv` to `manifest.csv` and populate it
only with recordings you have permission to use. The validator checks required
metadata, duplicate utterance IDs, allowed splits, speaker overlap between
splits, and that audio paths stay under the supplied audio root and exist.
For a metadata-only check before audio is in place, add
`--skip-audio-check`. For corpora where speaker-independent splits are not
possible, `--allow-speaker-overlap` makes that choice explicit; document it in
the paper.

## Data and checkpoints

Do not commit raw audio, personal information, credentials, or model weights.
Store approved data in an access-controlled location and keep only a sanitized
manifest in this repository. Read [data/README.md](data/README.md) and
[docs/data-governance.md](docs/data-governance.md) before collecting or sharing
speech. Never publish a speaker-identifying sample without explicit permission.

No license has been selected for this repository yet. Until maintainers choose
and add one, do not assume that the code or future data may be reused or
redistributed. Third-party model, codec, and corpus licenses must be checked
separately.

## Research integrity

Use the protocol in [docs/evaluation.md](docs/evaluation.md), report failed and
negative results, and separate speaker-independent from seen-speaker
evaluation. Do not publish unsupported performance claims. See
[docs/paper-outline.md](docs/paper-outline.md) for a paper checklist and
[CONTRIBUTING.md](CONTRIBUTING.md) for development rules.

## Status

This is an early scaffold. The neural model, data collection, training recipes,
and empirical evaluation remain future work; see
[docs/architecture.md](docs/architecture.md) for the proposed implementation
sequence.
