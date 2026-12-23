# Proposed system architecture

This is a research hypothesis and implementation plan, not a claim that the
model has been built or evaluated. Compare against established TTS systems and
report results before making quality claims.

## Data flow

```text
Hausa text ──> text/phoneme encoder ─────┐
Variety ID ──> variety embedding ────────┼─> conditional autoregressive
Speaker ID ──> speaker embedding ────────┘   speech-token model
                                                   │
                                      discrete codec token sequence
                                                   │
                                      neural audio codec decoder
                                                   │
                                             speech waveform
```

The initial system should be a text-conditioned speech-token language model.
Add speaker and variety conditioning only as separate, measurable ablations.
Use a pretrained neural codec only after checking its training data,
reproduction details, and license; a codec trained mostly on other languages
may distort Hausa phonetics and prosody.

## Candidate modules

1. **Text representation:** Start with normalized Hausa orthographic text and a
   character/subword tokenizer. Compare a Hausa-aware grapheme-to-phoneme
   representation or pronunciation lexicon where available. Hausa tone and
   vowel length may be under-marked in ordinary writing; document this
   limitation, preserve source spellings, and do not invent pronunciation
   labels.
2. **Conditioning:** Represent optional speaker and self-reported variety IDs
   as learned embeddings. Inject them with cross-attention or conditional
   normalization in the token predictor. Provide an unconditional/unknown
   condition for robustness. Do not assume a variety label corresponds to one
   homogeneous accent.
3. **Speech-token predictor:** Predict codec tokens autoregressively, initially
   with a causal Transformer. Establish a small reproducible baseline before
   scaling. Track model size, token rate, context length, optimizer, seed, and
   compute.
4. **Waveform decoder:** Decode token sequences with the codec's released
   decoder. Record the codec version and license and keep codec provenance
   fixed across comparisons.
5. **Inference:** Accept Hausa text and optional approved speaker/variety
   controls; validate requested IDs. Never expose a participant's identity
   through the API or logs.

## Recommended implementation sequence

1. Agree on an ethics-approved collection and data-access plan.
2. Validate the manifest and establish train/validation/test splits by speaker.
3. Measure text normalization, pronunciation coverage, duration, and recording
   quality before training.
4. Build a simple grapheme-based TTS baseline and an SLM-token baseline with no
   variety control.
5. Add speaker conditioning; evaluate seen- and unseen-speaker behavior.
6. Add variety conditioning as a controlled ablation; evaluate each variety
   only where sufficient, consented, representative data exists.
7. Release training/evaluation scripts and a model card only if licenses and
   consent permit release.

## Open decisions to document before experiments

- Which Hausa writing conventions, orthographic normalization, and tone-marking
  policy will be used?
- Which self-reported variety labels are meaningful, safe, and adequately
  represented? Permit `unspecified` and participant-preferred descriptions.
- Which speech codec and baseline models can legally be used and redistributed?
- What data volume, speaker diversity, hardware, and compute budget are feasible?
- Which consent scope allows model training, public demos, checkpoint release,
  and commercial reuse, if any?

## Experiments and ablations

At minimum compare: an existing strong multilingual or low-resource TTS
baseline; an SLM without speaker/variety controls; the same SLM with speaker
conditioning; and the same SLM with variety conditioning. Keep data, text
normalization, splits, codec, decoding settings, and evaluation prompts
consistent. Include a text-representation ablation if a defensible Hausa
phoneme/lexicon resource is available. Report compute and failures as well as
successful runs.
