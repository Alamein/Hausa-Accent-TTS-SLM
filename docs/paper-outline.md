# Paper outline and submission checklist

Use this as a planning template, not as evidence of completed work.

1. **Title and abstract:** State the task (multilingual text-to-speech with a Nigerian
   Hausa accent), the languages and accent scope, method, data and evaluation at
   a high level. Add numerical claims only after analysis.
2. **Motivation and contributions:** Explain the gap and list contributions
   that are directly supported by released artifacts and experiments.
3. **Related work:** Cover low-resource and multilingual TTS, accent-adaptive
   and cross-lingual speech generation, fine-tuning of pretrained speech models,
   small speech-token language models, Hausa language resources,
   pronunciation/orthography, and responsible speech data. Verify citations and distinguish related systems.
4. **Data:** Describe source, consent, license/access, collection protocol,
   speaker-disjoint splits, text normalization, recording conditions, coverage,
   exclusions, and limitations without exposing participant identities.
5. **Method:** Specify the pretrained base model, text representation,
   codec provenance, fine-tuning strategy, conditioning, training objective,
   decoding, and compute.
6. **Experimental setup:** State baselines (including the unadapted pretrained model),
   ablations, metrics, cross-lingual accent-consistency checks, human-listener
   protocol, random seeds, and test-set protection.
7. **Results:** Report all planned comparisons, uncertainty, negative results,
   and subgroup limitations. Avoid unsupported causal or generalization claims.
8. **Ethics, limitations, and impact:** Discuss voice privacy, consent,
   misrepresentation, accent stereotyping, access, and risks of misuse.
9. **Artifacts:** Link code, versions, model/data cards, licenses, and access
   process only where sharing is authorized.

## Before submission

- [ ] Confirm institutional ethics approval and consent scope.
- [ ] Verify every dataset, model, codec, and code license.
- [ ] Re-run final evaluation from recorded configurations.
- [ ] Ensure test examples and plots do not identify participants.
- [ ] Report compute, exclusions, failed runs, limitations, and uncertainty.
- [ ] Ensure paper claims match the experiments and released artifacts.
- [ ] Ask contributors and participants for any required attribution or review.
