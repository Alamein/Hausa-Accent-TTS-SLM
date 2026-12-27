# Dataset layout

This repository intentionally contains no speech recordings. Store audio in a
separately access-controlled location until consent, access, retention, and
redistribution terms are settled for every speaker and source.

## Manifest

Copy `metadata/manifest.template.csv` to `metadata/manifest.csv` in your local
workspace. The latter is ignored by Git. Required columns:

| Column | Meaning |
| --- | --- |
| `utterance_id` | Stable, non-identifying unique recording ID |
| `audio_path` | Path relative to the chosen audio root |
| `text` | Exact spoken transcript in the language spoken, preserving its orthography (for example Hausa or English) |
| `speaker_id` | Random pseudonymous ID; keep the identity key separately |
| `variety` | Consented self-description of the speaker's accent/variety using a documented label scheme, or `unspecified` |
| `split` | `train`, `validation`, or `test` |

The target speakers are native Nigerian Hausa-accented speakers. Recordings may
cover more than one language, so the transcript should always match the language
actually spoken. Because the project aims to work with relatively limited
regional speech data, document how many speakers, utterances, and hours each
language contributes.

Do not put names, phone numbers, exact addresses, or free-text biographies in
the manifest. Keep any consent or contact records outside the repository and
limit access to authorized custodians.

## Audio conventions

Use lossless source audio where possible. Record sample rate, channel count,
microphone, room, recording date precision, normalization, resampling, and
exclusions in a separate non-identifying experiment log. Do not silently
resample or normalize recordings. Preserve an immutable copy of approved
originals and document transformations.

Use a split assignment that prevents the same speaker leaking across train,
validation, and test unless a documented, explicitly named seen-speaker
experiment requires overlap. Keep the final test set untouched during model and
hyperparameter selection.

## Before collection or release

Obtain informed consent in a language participants understand. Explain the
intended research, possible public or commercial use, voice-identification
risks, retention period, withdrawal process, and whether a recording or derived
model may be shared. Participation must be voluntary. Record the permitted
uses and the associated data license or access conditions.

Follow applicable institutional ethics review, local law, and the project's
[data-governance policy](../docs/data-governance.md). A public code repository
does not make the audio or its metadata public-domain material.
