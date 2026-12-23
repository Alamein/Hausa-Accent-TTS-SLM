# Evaluation protocol

Write the protocol and split assignments before comparing systems. Keep the
test set untouched for final reporting; perform model selection on validation
data only. Report confidence intervals or uncertainty and the number of
speakers and utterances behind each result.

## Data splits and coverage

- Prefer speaker-disjoint train, validation, and test splits. Name any
  seen-speaker condition explicitly and do not conflate it with unseen-speaker
  generalization.
- Report counts by split and consented variety label, as well as duration,
  text length, recording conditions, exclusions, and missing metadata.
- Check that test prompts cover the intended Hausa text phenomena and that
  transcription/normalization rules are applied consistently.
- Avoid claiming performance for underrepresented varieties. Describe the
  sampling limits and uncertainty.

## Objective measures

Report intelligibility (for example, word error rate from a suitable Hausa ASR
system) only alongside the ASR system, its language coverage, normalization,
and known biases. Automated ASR scores are not ground truth and may penalize
valid orthographic variants. Where feasible, validate transcripts with fluent
Hausa speakers.

Report naturalness and speaker/variety similarity as separate outcomes.
Objective audio measures such as duration, signal-to-noise ratio, or
spectral-distance metrics are diagnostic rather than substitutes for listener
judgment. State exact implementations and versions.

## Human evaluation

Use a preregistered or documented, randomized, blinded listening protocol with
fluent Hausa listeners and informed consent. Include natural reference speech,
the proposed model, and relevant baselines. Collect separate ratings for
intelligibility, naturalness, and perceived variety match; do not treat these
as interchangeable. Include an option to skip unfamiliar or ambiguous samples.
Report listener counts, stimuli, scale anchors, exclusions, aggregation, and
uncertainty. Compensate participants fairly and protect their responses.

## Reproducibility

For every run record code revision, dataset version and access scope, split
manifest hash, tokenizer and normalization version, codec/model source and
license, hyperparameters, random seeds, hardware, training duration, decoding
settings, failed runs, and evaluation scripts. Never store private audio or
speaker-identifying metadata in public logs.

## Claims

Use appropriately narrow claims (for example, "on this held-out test set")
and distinguish objective measurements from human judgments. Discuss
orthographic ambiguity, source-data bias, speaker coverage, consent limits,
codec mismatch, and generalization risks. Do not use demographic labels as
quality proxies.
