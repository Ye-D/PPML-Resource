![Privacy-Preserving Machine Learning](assets/header.svg)

Research on protecting training data, queries and model weights during training and inference.

**[2026 by topic](papers/2026.md)** · **[2026 by venue](papers/venues.md)** · [2025](2025-%3E.md#2025) · [Archive](%3C-2025.md) · [Libraries](%3C-2025.md#libraries-and-frameworks)

## Where to start

- **Running a transformer on private inputs?** Start with the [protocol comparison](https://www.usenix.org/conference/usenixsecurity26/presentation/chen-yuntian), then compare [Euston](https://eprint.iacr.org/2026/046.pdf) and [MOAI](https://iclr.cc/virtual/2026/poster/10007255) on non-interactive inference.
- **Training on encrypted data?** Compare [ReBoot](https://ojs.aaai.org/index.php/AAAI/article/view/39670) for neural network training with [Felid](https://neurips.cc/virtual/2026/poster/148321) for transformer fine-tuning.
- **Auditing a privacy guarantee?** Read about [shuffling in DP-SGD](https://www.ndss-symposium.org/ndss-paper/to-shuffle-or-not-to-shuffle-auditing-dp-sgd-with-shuffling/) and [the gap between provable and auditable privacy](https://neurips.cc/virtual/2026/poster/150370).

<!-- catalog -->
## 2026 collection

**158 papers** across **20 venues** · Updated 13 December 2026 · [CSV](papers/2026.csv)

| Topic | Research focus | Papers |
| :--- | :--- | ---: |
| [Private language model inference](papers/2026.md#private-language-model-inference) | Transformers, decoding, expert routing and retrieval | 18 |
| [Secure inference](papers/2026.md#secure-inference) | Encrypted networks, decision trees, compilers and accelerators | 19 |
| [Confidential serving](papers/2026.md#confidential-serving) | Trusted hardware, distributed serving and split inference | 10 |
| [Secure training](papers/2026.md#secure-training) | Encrypted training, multi-party computation and fine-tuning | 8 |
| [Federated learning](papers/2026.md#federated-learning) | Secure aggregation, distributed privacy and client updates | 18 |
| [Private learning](papers/2026.md#private-learning) | Differential privacy, optimization, accounting and auditing | 23 |
| [Private generation](papers/2026.md#private-generation) | Private language models, synthesis and alignment | 19 |
| [Verifiable ML](papers/2026.md#verifiable-ml) | Zero-knowledge proofs, auditability and proof soundness | 12 |
| [Privacy leakage](papers/2026.md#privacy-leakage) | Model extraction, gradient inversion and membership inference | 31 |

### Browse by venue

| Area | Venues | Papers |
| :--- | :--- | ---: |
| Security | [IEEE S&P](papers/venues.md#ieee-sp) · [ACM CCS](papers/venues.md#acm-ccs) · [USENIX Security](papers/venues.md#usenix-security) · [NDSS](papers/venues.md#ndss) | 64 |
| Cryptography | [EUROCRYPT](papers/venues.md#eurocrypt) · [CRYPTO](papers/venues.md#crypto) · [ASIACRYPT](papers/venues.md#asiacrypt) | 8 |
| Machine learning | [ICLR](papers/venues.md#iclr) · [ICML](papers/venues.md#icml) · [NeurIPS](papers/venues.md#neurips) | 59 |
| Additional AI | [AAAI](papers/venues.md#aaai) · [IJCAI](papers/venues.md#ijcai) | 13 |
| Systems | [SOSP](papers/venues.md#sosp) · [OSDI](papers/venues.md#osdi) · [NSDI](papers/venues.md#nsdi) · [MLSys](papers/venues.md#mlsys) | 8 |
| Architecture | [ASPLOS](papers/venues.md#asplos) · [ISCA](papers/venues.md#isca) · [MICRO](papers/venues.md#micro) · [HPCA](papers/venues.md#hpca) | 6 |

Counts cover selected papers. Each contribution is counted once, including papers presented as both talks and posters. [Selection criteria and sources](CONTRIBUTING.md#selection-criteria)
<!-- /catalog -->

## Earlier work and tools

[2025 papers](2025-%3E.md#2025) · [Secure ML](%3C-2025.md#secure-machine-learning) · [MPC](%3C-2025.md#mpc) · [Zero knowledge](%3C-2025.md#zero-knowledge-for-machine-learning) · [Federated learning](%3C-2025.md#federated-learning) · [Privacy leakage](%3C-2025.md#privacy-leakages-of-mlfl) · [Blogs](%3C-2025.md#blogs) · [Libraries and frameworks](%3C-2025.md#libraries-and-frameworks)

## Suggest a paper

We welcome [pull requests](CONTRIBUTING.md) with the paper title, venue, year, a stable link and a short note on its relevance to PPML. Questions are welcome at [dongyecho@gmail.com](mailto:dongyecho@gmail.com).
