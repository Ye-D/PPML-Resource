![Privacy-Preserving Machine Learning](assets/header.svg)

A curated collection of papers and tools for protecting training data, queries and model weights.

**[2026 by topic](papers/2026.md)** · **[2026 by venue](papers/venues.md)** · [2025](2025-%3E.md#2025) · [Earlier papers](%3C-2025.md) · [Tools and tutorials](RESOURCES.md) · [Contribute](CONTRIBUTING.md)

<!-- catalog -->
## 2026 collection

**158 papers** · **9 topics** · **20 venues** · [CSV](papers/2026.csv) · [Selection criteria](CONTRIBUTING.md#selection-criteria)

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
| Security | [IEEE S&P](papers/venues.md#ieee-sp) (9) · [ACM CCS](papers/venues.md#acm-ccs) (23) · [USENIX Security](papers/venues.md#usenix-security) (20) · [NDSS](papers/venues.md#ndss) (12) | 64 |
| Cryptography | [EUROCRYPT](papers/venues.md#eurocrypt) (1) · [CRYPTO](papers/venues.md#crypto) (4) · [ASIACRYPT](papers/venues.md#asiacrypt) (3) | 8 |
| Machine learning | [ICLR](papers/venues.md#iclr) (20) · [ICML](papers/venues.md#icml) (19) · [NeurIPS](papers/venues.md#neurips) (20) | 59 |
| Additional AI | [AAAI](papers/venues.md#aaai) (10) · [IJCAI](papers/venues.md#ijcai) (3) | 13 |
| Systems | [SOSP](papers/venues.md#sosp) (1) · [OSDI](papers/venues.md#osdi) (1) · [NSDI](papers/venues.md#nsdi) (1) · [MLSys](papers/venues.md#mlsys) (5) | 8 |
| Architecture | [ASPLOS](papers/venues.md#asplos) (1) · [ISCA](papers/venues.md#isca) (1) · [MICRO](papers/venues.md#micro) (3) · [HPCA](papers/venues.md#hpca) (1) | 6 |

Updated 13 December 2026. Counts include each selected paper once, regardless of presentation format.
<!-- /catalog -->

## Reading paths

| Research question | Suggested reading |
| :--- | :--- |
| How do I run a transformer on private inputs? | Start with the [protocol comparison](https://www.usenix.org/conference/usenixsecurity26/presentation/chen-yuntian), then compare [Euston](https://eprint.iacr.org/2026/046.pdf) and [MOAI](https://iclr.cc/virtual/2026/poster/10007255) on non-interactive inference. |
| How do I train on encrypted data? | Compare [ReBoot](https://ojs.aaai.org/index.php/AAAI/article/view/39670) for neural network training with [Felid](https://neurips.cc/virtual/2026/poster/148321) for transformer fine-tuning. |
| How do I audit a privacy guarantee? | Read about [shuffling in DP-SGD](https://www.ndss-symposium.org/ndss-paper/to-shuffle-or-not-to-shuffle-auditing-dp-sgd-with-shuffling/) and [the gap between provable and auditable privacy](https://neurips.cc/virtual/2026/poster/150370). |

## Earlier work and tools

- **Papers** · [2025](2025-%3E.md#2025) · [Secure ML](%3C-2025.md#secure-machine-learning) · [MPC](%3C-2025.md#mpc) · [Zero knowledge](%3C-2025.md#zero-knowledge-for-machine-learning) · [Federated learning](%3C-2025.md#federated-learning) · [Privacy leakage](%3C-2025.md#privacy-leakages-of-mlfl)
- **Software** · [ML frameworks](RESOURCES.md#machine-learning-frameworks) · [MPC](RESOURCES.md#multi-party-computation) · [Homomorphic encryption](RESOURCES.md#homomorphic-encryption) · [Implementations and benchmarks](RESOURCES.md#implementations-and-benchmarks)
- **Learning resources** · [Blogs and tutorials](RESOURCES.md#blogs-and-tutorials)

## Contribute

[Suggest a paper or tool](CONTRIBUTING.md) or contact [dongyecho@gmail.com](mailto:dongyecho@gmail.com).
