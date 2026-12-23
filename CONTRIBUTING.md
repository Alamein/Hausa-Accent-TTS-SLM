# Contributing

Contributions to research tooling, documentation, and reproducibility are
welcome. Before proposing collection or model changes, read
[the data-governance policy](docs/data-governance.md) and
[the evaluation protocol](docs/evaluation.md).

## Branches and pull requests

- Never push changes directly to `main`. Create a separate branch for every
  contribution or update, then open a pull request (PR) against `main`.
- Name your branch using
  `username/contribution-title-what-you-worked-on`, for example
  `alamein/add-manifest-validation` or
  `mbhbb-doe/document-hausa-evaluation`.
- Keep each PR focused on one contribution, describe the changes and
  verification performed, and address review feedback with updates to the
  same branch.

## Development

- Use Python 3.10+ and the existing standard-library-first implementation.
- Create a virtual environment and install development tools with
  `python -m pip install -e ".[dev]"`.
- Run `python -m unittest discover -s tests -v` and `ruff check .` before
  opening a pull request.
- Keep changes focused, typed where useful, and covered by tests for new
  behavior.
- Do not add a dependency, dataset, checkpoint, or external service without
  explaining its purpose, license, privacy implications, and reproducibility
  impact.

## Data and research changes

- Never add raw recordings, names, contact details, consent forms, or other
  identifying information to Git.
- Only use data with documented, informed permission for the intended
  collection, research, and release.
- Preserve speaker-independent test splits when feasible and never tune on the
  test set.
- Document corpus provenance, exclusions, preprocessing, model versions, seeds,
  and evaluation details. Report limitations and negative results.
- Do not label speakers by ethnicity or infer a speaker's identity or
  geographical origin from their voice.

By submitting a contribution, you confirm that you have the right to submit it.
The project has not yet selected a code or data license; contribution does not
grant rights to third-party data or materials.
