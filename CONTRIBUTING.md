# Contributing to PPML Resource

[Home](README.md) · [Topic index](papers/2026.md) · [Venue index](papers/venues.md) · [Tools and tutorials](RESOURCES.md)

## Selection criteria

Choose work that directly studies one of these questions.

- How can a model train or make predictions without exposing a participant’s data, a query or model parameters?
- How can a client verify a private computation or audit a learning algorithm’s privacy guarantee?
- What can an observer recover about individual examples, federated updates or model weights?

The [venue index](papers/venues.md) links to the official programs, proceedings and accepted-paper lists used for the 2026 selection. Check the title and conference year there first. An earlier ePrint or arXiv date is fine when a conference record establishes acceptance. Use one entry for all versions of a paper.

We include cryptographic primitives when the paper develops them for a concrete ML operation or evaluates them on a neural network. For example, [How to Batch Encrypted Linear Operations across Users](https://doi.org/10.1007/978-3-032-45169-9_4) studies batching for private LLM inference. We skip general encryption accelerators, federated optimization without a privacy contribution, workshop papers and invited talks. Model extraction and membership inference belong under **Privacy leakage**.

The 2026 list is selective. It includes the NeurIPS Evaluations and Datasets track, with that entry labeled in the topic index. The systems search also covered [FAST](https://www.usenix.org/conference/fast26/technical-sessions) and [SIGCOMM](https://conferences.sigcomm.org/sigcomm/2026/accepted/). No paper from those programs was selected for this edition.

## Add or correct a 2026 entry

1. Edit [2026.csv](papers/2026.csv). Reuse an existing topic key and venue name. Include a short focus phrase, the full title and a stable HTTPS link. The optional last column can hold a code repository, ePrint or OpenReview link. Quote fields containing commas.
2. For a new venue, add its area, name and official program URL to [venues.csv](papers/venues.csv).
3. Run the following from the repository root with Python 3.9 or later. No packages or network access are needed.

```sh
python3 scripts/catalog.py
python3 scripts/catalog.py --check
```

4. Include the CSV and rendered Markdown changes in the same pull request. Link to the conference record and explain the paper’s relevance in a sentence.

The script updates the collection section of the README and both 2026 indexes. It checks for duplicate titles and primary links, missing fields, unknown topics or venues and stale generated pages. Confirm the linked page and paper title manually.

## Earlier papers and tools

- Edit the [2025 list](2025-%3E.md#2025) or [archive](%3C-2025.md) directly. Put papers in the relevant topic and year group. Use an em dash when publication details are unknown.
- Add tools and tutorials to [RESOURCES.md](RESOURCES.md) under their primary use case. Link to the original repository or article and describe what it helps readers do in the pull request.
