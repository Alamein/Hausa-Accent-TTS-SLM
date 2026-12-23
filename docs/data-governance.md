# Data governance and responsible speech research

Voice recordings are sensitive. They can identify people and reveal
characteristics participants did not intend to disclose. Treat recordings,
transcripts linked to a speaker, and generated voice samples as potentially
identifying data.

## Minimum requirements

- Obtain informed, documented, voluntary consent before recording or using
  speech. Explain purposes, storage, access, model training, publication,
  demonstration, sharing, and foreseeable voice-identification risks in a
  language participants understand.
- Specify a withdrawal and deletion process and honor it where technically and
  legally possible. Explain limits after public release or training.
- Obtain appropriate institutional ethics review and follow applicable laws.
  This document is not legal or ethics-board approval.
- Collect only data necessary for the research. Use pseudonymous IDs and store
  identity keys and consent records separately with restricted access.
- Do not infer or assign ethnicity, nationality, or exact geographic origin
  from a voice. Variety metadata should be self-described, consented, optional,
  and documented. Allow participants to decline.
- Establish retention, access, incident-response, and deletion controls before
  collection. Keep private recordings out of source control, issue trackers,
  notebooks, and public model demos.
- Confirm rights and license terms for source corpora, pretrained models,
  speech codecs, and derivative artifacts. A source's public availability is
  not proof that research or redistribution is permitted.

## Release review

Before sharing audio, transcripts, embeddings, checkpoints, or demos, review
the exact consent scope and license with the relevant data custodians and
ethics body. Assess memorization and speaker re-identification risk. Release
only the minimum necessary material; consider controlled access or no release.
Document exclusions and limitations without revealing participant identities.

Maintain a data card describing provenance, consent scope, inclusion criteria,
recording conditions, demographics/variety metadata policy, known gaps, and
access conditions. Do not publish sensitive small-group statistics that could
identify individuals.
