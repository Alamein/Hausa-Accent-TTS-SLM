# Proposed system architecture

This is a research hypothesis and implementation plan, not a claim that the
model has been built or evaluated. Compare against established TTS systems and
report results before making quality claims.

## Data flow

```text
Text (multiple languages) ─> text/phoneme encoder ──┐
Variety ID (optional) ─────> variety embedding ─────┼─> pretrained multilingual
Speaker ID (optional) ─────> speaker embedding ─────┘   SLM TTS model, fine-tuned
                                                        on Hausa-accented speech
                                                   │
                                      discrete codec token sequence
                                                   │
                                      neural audio codec decoder
                                                   │
                                             speech waveform
```

The initial system should be an existing pretrained multilingual TTS model built
on a small language model (SLM) over speech tokens. Evaluate it as released, then
adapt it by fine-tuning on curated Nigerian Hausa-accented speech. Add speaker
and variety conditioning only as separate, measurable ablations. Use a
pretrained model or neural codec only after checking its training data,
reproduction details, and license; one trained mostly on other languages or
accents may distort Hausa-accented phonetics and prosody.

## Candidate modules

1. **Text representation:** Start with normalized orthographic text in each
   supported language and the pretrained model's character/subword tokenizer.
   Compare a grapheme-to-phoneme representation or pronunciation lexicon where
   available (including a Hausa-aware one for Hausa input). Hausa tone and
   vowel length may be under-marked in ordinary writing; document this
   limitation, preserve source spellings, and do not invent pronunciation
   labels.
2. **Conditioning:** Represent optional speaker and self-reported variety IDs
   as learned embeddings. Inject them with cross-attention or conditional
   normalization in the token predictor. Provide an unconditional/unknown
   condition for robustness. Do not assume a variety label corresponds to one
   homogeneous accent.
3. **Speech-token predictor:** Start from the pretrained model, which predicts
   codec tokens autoregressively, and fine-tune it on Hausa-accented speech.
   Establish a small reproducible baseline before scaling. Track the base
   checkpoint, fine-tuning method (full or parameter-efficient), model size,
   token rate, context length, optimizer, seed, and compute.
4. **Waveform decoder:** Decode token sequences with the codec's released
   decoder. Record the codec version and license and keep codec provenance
   fixed across comparisons.
5. **Inference:** Accept text in any supported language and optional approved
   speaker/variety controls; validate requested IDs. Never expose a participant's identity
   through the API or logs.

## Recommended implementation sequence

1. Agree on an ethics-approved collection and data-access plan.
2. Validate the manifest and establish train/validation/test splits by speaker.
3. Measure text normalization, pronunciation coverage, duration, and recording
   quality before training.
4. Evaluate the pretrained multilingual TTS model without adaptation as the
   baseline, then fine-tune it on Hausa-accented speech with no variety control.
5. Test cross-lingual generation: check that the Nigerian Hausa accent stays
   consistent across the supported languages.
6. Add speaker conditioning; evaluate seen- and unseen-speaker behavior.
7. Add variety conditioning as a controlled ablation; evaluate each variety
   only where sufficient, consented, representative data exists.
8. Release training/evaluation scripts and a model card only if licenses and
   consent permit release.

## Open decisions to document before experiments

- Which languages will be supported, and which writing conventions,
  orthographic normalization, and tone-marking policy (for Hausa) will be used
  for each?
- Which pretrained multilingual TTS model will be the starting point, and how
  will it be fine-tuned?
- Which self-reported variety labels are meaningful, safe, and adequately
  represented? Permit `unspecified` and participant-preferred descriptions.
- Which speech codec and baseline models can legally be used and redistributed?
- What data volume, speaker diversity, hardware, and compute budget are feasible?
- Which consent scope allows model training, public demos, checkpoint release,
  and commercial reuse, if any?

## Experiments and ablations

At minimum compare: the existing pretrained multilingual TTS baseline without
adaptation; the fine-tuned SLM without speaker/variety controls; the same SLM
with speaker conditioning; and the same SLM with variety conditioning. Keep data, text
normalization, splits, codec, decoding settings, and evaluation prompts
consistent. Include a text-representation ablation if a defensible phoneme/lexicon
resource is available, and report results for each supported language. Report compute and failures as well as
successful runs.
