![Privacy-Preserving Machine Learning](assets/header.svg)

Papers on **secure multi-party computation (MPC)** and **homomorphic encryption (HE)** for training and inference in classical machine learning, deep learning and large language models.

> [**PPML-Resource**](https://github.com/Ye-D/PPML-Resource) has been included in the IEEE Communications Society’s [**Best Readings in Privacy Preservation for Machine Learning in Communications**](https://www.comsoc.org/publications/best-readings/privacy-preservation-machine-learning-communications).

[MPC frameworks](RESOURCES.md#multi-party-computation) · [HE frameworks](RESOURCES.md#homomorphic-encryption) · [Selection criteria](CONTRIBUTING.md)

## Papers by year

[2027](#2027) · [2026](#2026) · [2025](#2025) · [2024](#2024) · [2023](#2023) · [2022](#2022) · [2021](#2021) · [2020](#2020) · [2019](#2019) · [2018](#2018) · [2017](#2017) · [2016](#2016) · [2015](#2015)

**MPC** · 2PC, 3PC and 4PC specify the number of parties. GC denotes garbled circuits and FSS denotes function secret sharing.

**HE** · FHE stands for fully homomorphic encryption. CKKS and TFHE are homomorphic encryption schemes.

## 2027

| Paper | Method | Venue |
| :--- | :--- | :--- |
| [Chameleon: Compute in HE, Re-encode via MPC for Private Transformer Inference](https://arxiv.org/abs/2612.11328) | MPC + HE | USENIX Security ([forthcoming per authors](https://guowen-xu.github.io/publications/#2027)) |

[Back to years](#papers-by-year)

## 2026

| Paper | Method | Venue |
| :--- | :--- | :--- |
| [ALKAID: Accelerating Three-Party Boolean Circuits by Mixing Correlations and Redundancy](https://doi.org/10.1109/tifs.2025.3648188) · [Code](https://github.com/CPS4AI/OpenAlkaid) | 3PC | IEEE TIFS |
| [Argmax and XGBoost Training over Fully Homomorphic Encryption](https://petsymposium.org/popets/2026/popets-2026-0010.php) | FHE | PoPETs |
| [Capricorn: Highly Efficient and Secure Mixture of Experts Inference Framework](https://neurips.cc/virtual/2026/poster/152572) · [OpenReview](https://openreview.net/forum?id=S71JaPVRqX) | MPC | NeurIPS |
| [Cerium: A Multi-GPU Framework for Terabyte-Scale Encrypted Inference](https://doi.org/10.1145/3830418.3843864) · [Code](https://github.com/CMU-CAOS/Cerium) | CKKS | SOSP |
| [CipherFlow: Compiling AI Programs for Efficient Cryptographically Secure Inference](https://neurips.cc/virtual/2026/poster/155825) · [OpenReview](https://openreview.net/forum?id=2b0g4FkPGD) · [Code](https://github.com/loopleap-lab/CipherFlow) | MPC + HE | NeurIPS |
| [CryptPEFT: Efficient and Private Neural Network Inference via Parameter-Efficient Fine-Tuning](https://www.ndss-symposium.org/ndss-paper/cryptpeft-efficient-and-private-neural-network-inference-via-parameter-efficient-fine-tuning/) · [Code](https://github.com/Saisai-Xia/CryptPEFT) | MPC | NDSS |
| [CURE: Privacy-Preserving Split Learning Done Right](https://petsymposium.org/popets/2026/popets-2026-0047.php) · [Code](https://github.com/CRYPTO-KU/CURE-Privacy-Preserving-Split-Learning) | HE | PoPETs |
| [Decor: Delegated Computation on Randomness for Secure Evaluation of Nonlinear Functions](https://doi.org/10.1109/sp63933.2026.00256) | MPC | IEEE S&P |
| [Euston: Efficient and User-Friendly Secure Transformer Inference with Non-Interactivity](https://doi.org/10.1109/sp63933.2026.00048) · [ePrint](https://eprint.iacr.org/2026/046.pdf) | CKKS | IEEE S&P |
| [Felid: A Flexible and Efficient Design for Transformer Fine-Tuning over Encrypted Data](https://neurips.cc/virtual/2026/poster/148321) · [OpenReview](https://openreview.net/forum?id=yglphSefi0) | FHE | NeurIPS |
| [FEnc2: Unifying Data Packing for Efficient Private Inference via Convolution and Architecture-Aware Fragment Encoding](https://doi.org/10.1109/isca66397.2026.00136) | CKKS | ISCA |
| [FHEON: A Configurable Framework for Developing Privacy-Preserving Encrypted Neural Networks](https://petsymposium.org/popets/2026/popets-2026-0133.php) · [Code](https://github.com/stamcenter/fheon) | CKKS | PoPETs |
| [FlexShark: Maliciously Secure Mixed-Bitwidth Transformer Inference with Efficient Modulus Conversion](https://collaboratecom.eai-conferences.org/2026/final-program/#:~:text=FlexShark) | 2PC | CollaborateCom |
| [FuseFSS: Efficient Secure LLM Inference with Function Secret Sharing](https://icml.cc/virtual/2026/poster/63483) · [OpenReview](https://openreview.net/forum?id=WpUpj8DrVB) · [Code](https://github.com/ponyyuhan/FuseFSS) | FSS | ICML |
| [G-HEMP: Fast Multi-GPU Private Inference for Large-Scale GCNs with Homomorphic Encryption](https://mlsys.org/virtual/2026/poster/3588) · [OpenReview](https://openreview.net/forum?id=RSTrFSPIMy) | HE | MLSys |
| [HEPIC: Private Inference over Homomorphic Encryption with Client Intervention](https://doi.org/10.1145/3779212.3790170) | HE | ASPLOS |
| [Hyperion: Private Token Sampling with Homomorphic Encryption](https://aclanthology.org/2026.acl-long.644/) | HE | ACL |
| [Improved Robust Verifiable Federated Learning Based on Packed Secret Sharing](https://neurips.cc/virtual/2026/poster/148144) · [OpenReview](https://openreview.net/forum?id=zvSw7s379j) · [Code](https://github.com/Jinhyeok1234/Improved-Robust-Verifiable-Federated-Learning-Based-on-Packed-Secret-Sharing) | MPC | NeurIPS |
| [Jaguar: Fast Private Neural Network Inference with Power-of-Two Homomorphic Arithmetic](https://neurips.cc/virtual/2026/poster/148765) · [OpenReview](https://openreview.net/forum?id=vEZC3kzDrD) · [Code](https://github.com/yellowon/Jaguar) | 2PC + HE | NeurIPS |
| [Kangaroo: A Private and Amortized Inference Framework over WAN for Large-Scale Decision Tree Evaluation](https://www.ndss-symposium.org/ndss-paper/kangaroo-a-private-and-amortized-inference-framework-over-wan-for-large-scale-decision-tree-evaluation/) | HE | NDSS |
| [LightShark: Actively Secure Machine-Learning Inference Based on Lightweight Authenticated Distributed Comparison Function](https://doi.org/10.1145/3830454.3832717) · [ePrint](https://eprint.iacr.org/2026/1487) | FSS | ACM CCS |
| [Low-Complexity Private Decision Tree Evaluation over Homomorphic Encryption](https://doi.org/10.1145/3830454.3832743) | HE | ACM CCS |
| [LUTHE: Breaking the Memory Wall of High-Precision Encrypted LLM Nonlinearities via GPU–CSD Co-Design](https://mingzhe-zhang.github.io/publications/MICRO2026-1) | FHE | MICRO |
| [M&M: Secure Two-Party Machine Learning Through Modulus Conversion and Mixed-Mode Protocols](https://doi.org/10.1109/TDSC.2025.3643323) · [ePrint](https://eprint.iacr.org/2025/1551) · [Code](https://github.com/CPS4AI/OpenMM) | 2PC | IEEE TDSC |
| [MOAI: Module-Optimizing Architecture for Non-Interactive Secure Transformer Inference](https://iclr.cc/virtual/2026/poster/10007255) · [OpenReview](https://openreview.net/forum?id=qJn4HtTzhH) | HE | ICLR |
| [Nudge: A Private Recommendations Engine](https://www.usenix.org/conference/usenixsecurity26/presentation/henzinger) · [Code](https://github.com/NudgeArtifact/private-recs) | 3PC | USENIX Security |
| [OptiPrime: Optimizing Private Inference through Protocol-Hardware Co-design](https://arxiv.org/abs/2609.16898) · [Code](https://github.com/PKU-SEC-Lab/OptiPrime) | MPC + HE | MICRO |
| [Orbit: Optimizing Rescale and Bootstrap Placement with Integer Linear Programming Techniques for Secure Inference](https://www.usenix.org/conference/usenixsecurity26/presentation/zhou) | CKKS | USENIX Security |
| [PackCNN: Adaptive Data Packing for BSGS-Based Privacy-Preserving Convolutional Neural Network Inference](https://doi.org/10.1145/3830454.3846737) | FHE | ACM CCS |
| [PAPER: Privacy-Preserving Convolutional Neural Networks using Low-Degree Polynomial Approximations and Structural Optimizations on Leveled FHE](https://doi.org/10.1145/3830454.3846703) | HE | ACM CCS |
| [PCFormer: Accelerating Privacy-preserving Transformer Inference by Partition and Combination](https://ojs.aaai.org/index.php/AAAI/article/view/40033) | MPC + HE | AAAI |
| [Practical Anonymous Two-Party Gradient Boosting Decision Tree](https://doi.org/10.1109/sp63933.2026.00084) · [Code](https://github.com/Tencent/PowerFL-AnonGBDT) | 2PC + HE | IEEE S&P |
| [PrivMark: Private Large Language Models Watermarking with MPC](https://doi.org/10.1109/icc59461.2026.11587775) · [Code](https://github.com/CPS4AI/OpenPrivMark) | 3PC | IEEE ICC |
| [RBOOT: Accelerating Homomorphic Neural Network Inference by Fusing ReLU within Bootstrapping](https://www.usenix.org/conference/usenixsecurity26/presentation/yang-zhaomin) | FHE | USENIX Security |
| [ReBoot: Encrypted Training of Deep Neural Networks with CKKS Bootstrapping](https://ojs.aaai.org/index.php/AAAI/article/view/39670) | CKKS | AAAI |
| [Revisiting ML Training under Fully Homomorphic Encryption: Convergence Guarantees, Differential Privacy, and Efficient Algorithms](https://icml.cc/virtual/2026/poster/65300) · [OpenReview](https://openreview.net/forum?id=ExQfs4Agz2) | FHE | ICML |
| [ROSETTA: Efficient and Accurate Privacy-Preserving LLM Decoding via Hybrid CKKS/TFHE Evaluation](https://doi.org/10.1145/3830454.3846549) | CKKS + TFHE | ACM CCS |
| [Scalable Privacy-Preserving Neural Network Training over Z2k via RMFE-Based Packing and Mixed-Circuit Computation](https://ojs.aaai.org/index.php/AAAI/article/view/40132) | MPC | AAAI |
| [SecMoE: Communication-Efficient Secure MoE Inference via Select-Then-Compute](https://ojs.aaai.org/index.php/AAAI/article/view/39721) | 2PC + HE | AAAI |
| [SecP-Tuning: Efficient Privacy-Preserving Prompt Tuning for Large Language Models via MPC](https://iclr.cc/virtual/2026/poster/10007974) · [OpenReview](https://openreview.net/forum?id=iJNM7KY8FD) | MPC | ICLR |
| [Secure and Privacy-Preserving Vertical Federated Learning](https://petsymposium.org/popets/2026/popets-2026-0099.php) | MPC | PoPETs |
| [Secure Inference for Diffusion Models via Unconditional Scores](https://iclr.cc/virtual/2026/poster/10011346) · [OpenReview](https://openreview.net/forum?id=6t9YPOZH0w) | 2PC | ICLR |
| [Secure Outlier-Aware Large Language Model Inference](https://iclr.cc/virtual/2026/poster/10009285) · [OpenReview](https://openreview.net/forum?id=Tmrjxq4d7w) | MPC | ICLR |
| [SHE-LoRA: Selective Homomorphic Encryption for Federated Tuning with Heterogeneous LoRA](https://iclr.cc/virtual/2026/poster/10009665) · [OpenReview](https://openreview.net/forum?id=PWChrnrw7Z) | HE | ICLR |
| [SMASH: Scalable Maliciously Secure Hybrid Multi-party Computation Framework for Privacy-Preserving Large Language Models](https://www.usenix.org/conference/usenixsecurity26/presentation/lv) · [Code](https://github.com/Rhyme595L/SMASH) | MPC | USENIX Security |
| [Training TFHE-Based Neural Networks with Approximated Floating-Point Arithmetic](https://petsymposium.org/popets/2026/popets-2026-0126.php) · [Code](https://github.com/emanicoletti/tfhe_floating_point_neural_networks) | TFHE | PoPETs |
| [Tricycle: Private Transformer Inference with Tricyclic Encodings](https://doi.org/10.1145/3830454.3846818) · [ePrint](https://eprint.iacr.org/2025/1200) | HE | ACM CCS |
| [ULD-Net: Enabling Ultra-Low-Degree Fully Polynomial Networks for Homomorphically Encrypted Inference](https://iclr.cc/virtual/2026/poster/10010171) · [OpenReview](https://openreview.net/forum?id=Jngc6oTe8R) | HE | ICLR |

[Back to years](#papers-by-year)

## 2025

| Paper | Method | Venue |
| :--- | :--- | :--- |
| [Athena: Accelerating Quantized Convolutional Neural Networks under Fully Homomorphic Encryption](https://doi.org/10.1145/3725843.3756103) | FHE | MICRO |
| [Breaking the Layer Barrier: Remodeling Private Transformer Inference with Hybrid CKKS and MPC](https://www.usenix.org/conference/usenixsecurity25/presentation/xu-tianshi) · [ePrint](https://eprint.iacr.org/2025/1532) · [Code](https://zenodo.org/records/15590214) | MPC + CKKS | USENIX Security |
| [BumbleBee: Secure Two-party Inference Framework for Large Transformers](https://www.ndss-symposium.org/ndss-paper/bumblebee-secure-two-party-inference-framework-for-large-transformers/) · [Code](https://github.com/AntCPLab/OpenBumbleBee) | 2PC + HE | NDSS |
| [Cinnamon: A Framework for Scale-Out Encrypted AI](https://doi.org/10.1145/3669940.3707260) | FHE | ASPLOS |
| [CipherPrune: Efficient and Scalable Private Transformer Inference](https://iclr.cc/virtual/2025/poster/28463) · [OpenReview](https://openreview.net/forum?id=mUMvr33FTu) · [Code](https://github.com/UCF-Lou-Lab-PET/cipher-prune-inference) | MPC + HE | ICLR |
| [Co-Prime: A Co-design Framework for Privacy Preserving Machine Learning on FPGA](https://doi.org/10.1145/3719027.3765090) | MPC | ACM CCS |
| [Comet: Accelerating Private Inference for Large Language Model by Predicting Activation Sparsity](https://doi.org/10.1109/sp61157.2025.00182) | MPC | IEEE S&P |
| [Communication Efficient Secure and Private Multi-Party Deep Learning](https://petsymposium.org/popets/2025/popets-2025-0010.php) | MPC | PoPETs |
| [CryptGNN: Enabling Secure Inference for Graph Neural Networks](https://doi.org/10.1145/3719027.3765232) · [Code](https://zenodo.org/records/17169228) | MPC | ACM CCS |
| [CryptoMoE: Privacy-Preserving and Scalable Mixture of Experts Inference via Balanced Expert Routing](https://neurips.cc/virtual/2025/poster/119592) · [OpenReview](https://openreview.net/forum?id=8pEqukyGrj) · [Code](https://github.com/PKU-SEC-Lab/CryptoMoE) | 2PC + HE | NeurIPS |
| [DCT-CryptoNets: Scaling Private Inference in the Frequency Domain](https://iclr.cc/virtual/2025/poster/28520) · [OpenReview](https://openreview.net/forum?id=lPJUQsSIxm) · [Code](https://github.com/ar-roy/dct-cryptonets) | FHE | ICLR |
| [DictPFL: Efficient and Private Federated Learning on Encrypted Gradients](https://neurips.cc/virtual/2025/poster/119806) · [OpenReview](https://openreview.net/forum?id=6FEpFCqH7o) · [Code](https://github.com/loopleap-lab/DictPFL) | HE | NeurIPS |
| [Distributed Private Aggregation in Graph Neural Networks](https://www.usenix.org/conference/usenixsecurity25/presentation/jia-huanhuan) · [Code](https://zenodo.org/records/15051828) | MPC | USENIX Security |
| [Efficient Decoding Methods for Language Models on Encrypted Data](https://aclanthology.org/2025.findings-ijcnlp.111/) | HE | IJCNLP–AACL Findings |
| [EncryptedLLM: Privacy-Preserving Large Language Model Inference via GPU-Accelerated Fully Homomorphic Encryption](https://icml.cc/virtual/2025/poster/45395) · [OpenReview](https://openreview.net/forum?id=PGNff6H1TV) | FHE | ICML |
| [FedShelter: Efficient privacy-preserving federated learning with poisoning resistance for resource-constrained IoT network](https://doi.org/10.1016/j.comnet.2025.111125) | 2PC | Computer Networks |
| [FicGCN: Unveiling the Homomorphic Encryption Efficiency from Irregular Graph Convolutional Networks](https://icml.cc/virtual/2025/poster/44172) · [OpenReview](https://openreview.net/forum?id=m74x7brnd6) | HE | ICML |
| [FLock: Robust and Privacy-Preserving Federated Learning based on Practical Blockchain State Channels](https://doi.org/10.1145/3696410.3714666) | MPC | WWW |
| [Gibbon: Faster Secure Two-party Training of Gradient Boosting Decision Tree](https://doi.org/10.1145/3719027.3744866) | 2PC | ACM CCS |
| [LOHEN: Layer-wise Optimizations for Neural Network Inferences over Encrypted Data with High Performance or Accuracy](https://www.usenix.org/conference/usenixsecurity25/presentation/nam-lohen) · [Code](https://github.com/SNUSOR-PECT/LOHEN_Public) | FHE | USENIX Security |
| [MD-SONIC: Maliciously-Secure Outsourcing Neural Network Inference With Reduced Online Communication](https://doi.org/10.1109/tifs.2025.3550834) · [Code](https://github.com/ysongzhang/fresco-md-sonic) | MPC | IEEE TIFS |
| [MIZAR: Boosting Secure Three-Party Deep Learning with Co-Designed Sign-Bit Extraction and GPU Acceleration](https://doi.org/10.1109/acsac67867.2025.00076) · [Code](https://github.com/CPS4AI/OpenMizar) | 3PC | ACSAC |
| [Mosformer: Maliciously Secure Three-Party Inference Framework for Large Transformers](https://eprint.iacr.org/2025/1510) | 3PC | ACM CCS |
| [MPCache: MPC-Friendly KV Cache Eviction for Efficient Private LLM Inference](https://neurips.cc/virtual/2025/poster/116363) · [OpenReview](https://openreview.net/forum?id=kd6hcHUl9C) · [Code](https://github.com/PKU-SEC-Lab/MPCache) | MPC | NeurIPS |
| [Multi-Party Collaborative Secure Inference Protocols for Vertically Distributed Feature Scenarios](https://ye-d.github.io/publications/#pub_2025_iie_cybersecurity) | HE + GC | Journal of Cyber Security |
| [OPA: One-Shot Private Aggregation with Single Client Interaction and Its Applications to Federated Learning](https://doi.org/10.1007/978-3-032-01913-4_10) · [ePrint](https://eprint.iacr.org/2024/723) | MPC | CRYPTO |
| [Optimizing Encrypted Neural Networks: Model Design, Quantization and Fine-Tuning Using FHEW/TFHE](https://petsymposium.org/popets/2025/popets-2025-0172.php) | TFHE | PoPETs |
| [Orion: A Fully Homomorphic Encryption Framework for Deep Learning](https://doi.org/10.1145/3676641.3716008) · [Code](https://github.com/baahl-nyu/orion) | FHE | ASPLOS |
| [PIGEON: A High Throughput Framework for Private Inference of Neural Networks using Secure Multiparty Computation](https://petsymposium.org/popets/2025/popets-2025-0090.php) · [Code](https://github.com/chart21/hpmpc#pigeon-private-inference-of-neural-networks) | MPC | PoPETs |
| [PrivDNFIS: Privacy-preserving and Efficient Deep Neuro-Fuzzy Inference System](https://ojs.aaai.org/index.php/AAAI/article/view/34222) | HE | AAAI |
| [PUMA: Secure Inference of LLaMA-7B in Five Minutes](https://doi.org/10.1051/sands/2025014) · [Code](https://github.com/CPS4AI/puma_benchmarks) | 3PC | Security and Safety |
| [SEAF: Secure Evaluation on Activation Functions with Dynamic Precision for Secure Two-Party Inference](https://www.usenix.org/conference/usenixsecurity25/presentation/guo-hao-seaf) | 2PC | USENIX Security |
| [SecEmb: Sparsity-Aware Secure Federated Learning of On-Device Recommender System with Large Embedding](https://icml.cc/virtual/2025/poster/44319) · [OpenReview](https://openreview.net/forum?id=j7H4mbeOI1) | FSS | ICML |
| [Secure Transformer Inference Made Non-interactive](https://www.ndss-symposium.org/ndss-paper/secure-transformer-inference-made-non-interactive/) · [Code](https://github.com/zju-abclab/NEXUS) | FHE | NDSS |
| [SHAFT: Secure, Handy, Accurate and Fast Transformer Inference](https://www.ndss-symposium.org/ndss-paper/shaft-secure-handy-accurate-and-fast-transformer-inference/) · [Code](https://github.com/andeskyl/SHAFT) | 2PC | NDSS |
| [SHARK: Actively Secure Inference Using Function Secret Sharing](https://doi.org/10.1109/sp61157.2025.00175) | FSS | IEEE S&P |
| [SIGuard: Guarding Secure Inference with Post Data Privacy](https://www.ndss-symposium.org/ndss-paper/siguard-guarding-secure-inference-with-post-data-privacy/) | MPC | NDSS |
| [SLOTHE: Lazy Approximation of Non-Arithmetic Neural Network Functions over Encrypted Data](https://www.usenix.org/conference/usenixsecurity25/presentation/nam-slothe) · [Code](https://github.com/SNUSOR-PECT/SLOTHE) | CKKS | USENIX Security |
| [THOR: Secure Transformer Inference with Homomorphic Encryption](https://doi.org/10.1145/3719027.3765150) · [ePrint](https://eprint.iacr.org/2024/1881) | HE | ACM CCS |
| [WPC: Weight Plaintext Compression for CNN Inference based on RNS-CKKS](https://doi.org/10.1145/3719027.3765022) | CKKS | ACM CCS |
| [XGT: Fast and Secure Decision Tree Training and Inference on GPUs](https://doi.org/10.1109/tdsc.2025.3597394) | MPC | IEEE TDSC |

[Back to years](#papers-by-year)

## 2024

| Paper | Method | Venue |
| :--- | :--- | :--- |
| [Accelerating Secure Collaborative Machine Learning with Protocol-Aware RDMA](https://www.usenix.org/conference/usenixsecurity24/presentation/ren) | MPC | USENIX Security |
| [BOLT: Privacy-Preserving, Accurate and Efficient Inference for Transformers](https://eprint.iacr.org/2023/1893) · [Code](https://github.com/cmu-cryptosystems/BOLT) | MPC + HE | IEEE S&P |
| [Comet: Communication-Efficient Batch Secure Three-Party Neural Network Inference with Client-Aiding](https://doi.org/10.1109/icc51166.2024.10623025) | 3PC | IEEE ICC |
| [Ents: An Efficient Three-party Training Framework for Decision Trees by Communication Optimization](https://arxiv.org/pdf/2406.07948) | 3PC | ACM CCS |
| [Fast and Accurate Homomorphic Softmax Evaluation](https://doi.org/10.1145/3658644.3670369) | HE | ACM CCS |
| [Fast and Private Inference of Deep Neural Networks by Co-designing Activation Functions](https://www.usenix.org/conference/usenixsecurity24/presentation/diaa) | MPC | USENIX Security |
| [GTree: GPU-friendly Privacy-preserving Decision Tree Training and Inference](https://doi.org/10.1109/trustcom63139.2024.00118) · [Code](https://github.com/secretflow/sml/tree/main/sml/tree) | 3PC | IEEE TrustCom |
| [Lightweight Secure Aggregation for Personalized Federated Learning with Backdoor Resistance](https://doi.org/10.1109/acsac63791.2024.00071) | 2PC | ACSAC |
| [MD-ML: Super Fast Privacy-Preserving Machine Learning for Malicious Security with a Dishonest Majority](https://www.usenix.org/conference/usenixsecurity24/presentation/yuan) | MPC | USENIX Security |
| [NeuJeans: Private Neural Network Inference with Joint Optimization of Convolution and FHE Bootstrapping](https://doi.org/10.1145/3658644.3690375) | FHE | ACM CCS |
| [Orca: FSS-based Secure Training and Inference with GPUs](https://www.computer.org/csdl/proceedings-article/sp/2024/313000a063/1RjEaAAmAAE) · [Code](https://github.com/mpc-msri/EzPC/tree/master/GPU-MPC/experiments/orca) | FSS | IEEE S&P |
| [PODI: A Private Object Detection Inference framework for autonomous vehicles](https://doi.org/10.1016/j.knosys.2024.112267) | 2PC | Knowledge-Based Systems |
| [Rhombus: Fast Homomorphic Matrix-Vector Multiplication for Secure Two-Party Inference](https://eprint.iacr.org/2024/1611) · [Code](https://github.com/2646jx/RhombusEnd2End) | 2PC + HE | ACM CCS |
| [Roger: A Round Optimized GPU-Friendly Secure Inference Framework](https://doi.org/10.1109/icc51166.2024.10622609) | 2PC | IEEE ICC |
| [Securely Training Decision Trees Efficiently](https://eprint.iacr.org/2024/1077) | MPC | ACM CCS |
| [SIGMA: Secure GPT Inference with Function Secret Sharing](https://petsymposium.org/popets/2024/popets-2024-0107.php) · [Code](https://github.com/mpc-msri/EzPC/tree/master/GPU-MPC/experiments/sigma) | FSS | PoPETs |

[Back to years](#papers-by-year)

## 2023

| Paper | Method | Venue |
| :--- | :--- | :--- |
| [Bicoptor: Two-round Secure Three-party Non-linear Computation without Preprocessing for Privacy-preserving Machine Learning](https://www.computer.org/csdl/proceedings-article/sp/2023/933600b295/1Js0DPq2AqQ) | 3PC | IEEE S&P |
| [Efficient 3PC for Binary Circuits with Application to Maliciously-Secure DNN Inference](https://www.usenix.org/conference/usenixsecurity23/presentation/li-yun) | 3PC | USENIX Security |
| [FlexBNN: Fast Private Binary Neural Network Inference With Flexible Bit-Width](https://doi.org/10.1109/tifs.2023.3265342) | 3PC | IEEE TIFS |
| [HELiKs: HE Linear Algebra Kernels for Secure Inference](https://doi.org/10.1145/3576915.3623136) | HE | ACM CCS |
| [Meteor: Improved Secure 3-Party Neural Network Inference with Reducing Online Communication Costs](https://doi.org/10.1145/3543507.3583272) · [Code](https://github.com/CPS4AI/OpenMeteor) | 3PC | WWW |
| [MPCFormer: Fast, Performant and Private Transformer Inference with MPC](https://openreview.net/forum?id=CWmvjOEhgH-) · [Code](https://github.com/DachengLi1/MPCFormer) | MPC | ICLR |
| [REDsec: Running Encrypted Discretized Neural Networks in Seconds](https://www.ndss-symposium.org/ndss-paper/redsec-running-encrypted-discretized-neural-networks-in-seconds/) | FHE | NDSS |
| [Secure Floating-Point Training](https://www.usenix.org/conference/usenixsecurity23/presentation/rathee) · [Code](https://github.com/mpc-msri/EzPC/tree/master/Beacon) | 2PC | USENIX Security |
| [Squirrel: A Scalable Secure Two-Party Computation Framework for Training Gradient Boosting Decision Tree](https://www.usenix.org/conference/usenixsecurity23/presentation/lu) | 2PC | USENIX Security |

[Back to years](#papers-by-year)

## 2022

| Paper | Method | Venue |
| :--- | :--- | :--- |
| [ABNN²: Secure Two-Party Arbitrary-Bitwidth Quantized Neural Network Predictions](https://doi.org/10.1145/3489517.3530680) | 2PC | DAC |
| [Cheetah: Lean and Fast Secure Two-Party Deep Neural Network Inference](https://eprint.iacr.org/2022/207) · [Code](https://github.com/Alibaba-Gemini-Lab/OpenCheetah) | 2PC + HE | USENIX Security |
| [Distributed Fog Computing and Federated-Learning-Enabled Secure Aggregation for IoT Devices](https://doi.org/10.1109/jiot.2022.3176305) | MPC | IEEE Internet of Things Journal |
| [Iron: Private Inference on Transformers](https://proceedings.neurips.cc/paper_files/paper/2022/hash/64e2449d74f84e5b1a5c96ba7b3d308e-Abstract-Conference.html) · [Code](https://github.com/xingpz2008/Iron) | MPC + HE | NeurIPS |
| [Secure Poisson Regression](https://www.usenix.org/conference/usenixsecurity22/presentation/kelkar) | 2PC | USENIX Security |
| [Secure Quantized Training for Deep Learning](https://proceedings.mlr.press/v162/keller22a.html) | MPC | ICML |
| [SecureBiNN: 3-Party Secure Computation for Binarized Neural Network Inference](https://link.springer.com/chapter/10.1007/978-3-031-17143-7_14) | 3PC | ESORICS |
| [SIMC: ML Inference Secure Against Malicious Clients at Semi-Honest Cost](https://www.usenix.org/conference/usenixsecurity22/presentation/chandran) | HE + GC | USENIX Security |
| [SortingHat: Efficient Private Decision Tree Evaluation via Homomorphic Encryption and Transciphering](https://eprint.iacr.org/2022/757) | HE | ACM CCS |
| [Tetrad: Actively Secure 4PC for Secure Training and Inference](https://arxiv.org/abs/2106.02850) | 4PC | NDSS |

[Back to years](#papers-by-year)

## 2021

| Paper | Method | Venue |
| :--- | :--- | :--- |
| [Banners: Binarized Neural Networks with Replicated Secret Sharing](https://doi.org/10.1145/3437880.3460394) | MPC | IH&MMSec |
| [Cerebro: A Platform for Multi-Party Cryptographic Collaborative Learning](https://www.usenix.org/conference/usenixsecurity21/presentation/zheng) · [Code](https://github.com/mc2-project/cerebro) | MPC | USENIX Security |
| [CryptGPU: Fast Privacy-Preserving Machine Learning on the GPU](https://arxiv.org/abs/2104.10949) · [Code](https://github.com/jeffreysijuntan/CryptGPU) | MPC | IEEE S&P |
| [FALCON: Honest-Majority Maliciously Secure Framework for Private Deep Learning](https://arxiv.org/abs/2004.02229) · [Code](https://github.com/snwagh/falcon-public) | 3PC | PoPETs |
| [FLOD: Oblivious Defender for Private Byzantine-Robust Federated Learning with Dishonest-Majority](https://doi.org/10.1007/978-3-030-88418-5_24) · [Code](https://github.com/Ye-D/CryptoFL) | 2PC + HE | ESORICS |
| [GForce: GPU-Friendly Oblivious and Rapid Neural Network Inference](https://www.usenix.org/conference/usenixsecurity21/presentation/ng) · [Code](https://github.com/Lucieno/gforce-public) | MPC + HE | USENIX Security |
| [MUSE: Secure Inference Resilient to Malicious Clients](https://www.usenix.org/conference/usenixsecurity21/presentation/lehmkuhl) · [Code](https://github.com/mc2-project/muse) | 2PC + GC | USENIX Security |
| [POSEIDON: Privacy-Preserving Federated Neural Network Learning](https://www.ndss-symposium.org/wp-content/uploads/ndss2021_6C-1_24119_paper.pdf) | HE | NDSS |
| [SIRNN: A Math Library for Secure RNN Inference](https://eprint.iacr.org/2021/459) · [Code](https://github.com/mpc-msri/EzPC/tree/master/SIRNN) | 2PC | IEEE S&P |
| [SWIFT: Super-fast and Robust Privacy-Preserving Machine Learning](https://arxiv.org/abs/2005.10296) | 3PC | USENIX Security |
| [When Homomorphic Encryption Marries Secret Sharing: Secure Large-Scale Sparse Logistic Regression and Applications in Risk Control](https://arxiv.org/abs/2008.08753) | MPC + HE | KDD |

[Back to years](#papers-by-year)

## 2020

| Paper | Method | Venue |
| :--- | :--- | :--- |
| [An Efficient 3-Party Framework for Privacy-Preserving Neural Network Inference](https://link.springer.com/chapter/10.1007/978-3-030-58951-6_21) | 3PC | ESORICS |
| [BatchCrypt: Efficient Homomorphic Encryption for Cross-Silo Federated Learning](https://www.usenix.org/conference/atc20/presentation/zhang-chengliang) | HE | USENIX ATC |
| [BLAZE: Blazing Fast Privacy-Preserving Machine Learning](https://www.ndss-symposium.org/ndss-paper/blaze-blazing-fast-privacy-preserving-machine-learning/) | 3PC | NDSS |
| [CrypTFlow2: Practical 2-Party Secure Inference](https://arxiv.org/abs/2010.06457) · [Code](https://github.com/mpc-msri/EzPC/tree/master/SCI) | 2PC | ACM CCS |
| [CrypTFlow: Secure TensorFlow Inference](https://www.microsoft.com/en-us/research/publication/cryptflow-secure-tensorflow-inference/) · [Code](https://github.com/mpc-msri/EzPC/tree/master/Athos) | MPC | IEEE S&P |
| [Delphi: A Cryptographic Inference Service for Neural Networks](https://eprint.iacr.org/2020/050) · [Code](https://github.com/mc2-project/delphi) | HE + GC | USENIX Security |
| [EaSTFLy: Efficient and secure ternary federated learning](https://doi.org/10.1016/j.cose.2020.101824) · [Code](https://github.com/Ye-D/CryptoFL) | MPC + HE | Computers & Security |
| [Efficient and Secure Federated Learning Based on Secret Sharing and Gradients Selection](https://crad.ict.ac.cn/cn/article/pdf/preview/10.7544/issn1000-1239.2020.20200463.pdf) | MPC | Journal of Computer Research and Development |
| [Glyph: Fast and Accurately Training Deep Neural Networks on Encrypted Data](https://arxiv.org/abs/1911.07101) | HE | NeurIPS |
| [Trident: Efficient 4PC Framework for Privacy Preserving Machine Learning](https://eprint.iacr.org/2019/1315) | 4PC | NDSS |

[Back to years](#papers-by-year)

## 2019

| Paper | Method | Venue |
| :--- | :--- | :--- |
| [CHET: An Optimizing Compiler for Fully-Homomorphic Neural-Network Inferencing](https://doi.org/10.1145/3314221.3314628) | FHE | PLDI |
| [Efficient Multi-Key Homomorphic Encryption with Packed Ciphertexts with Application to Oblivious Neural Network Inference](https://doi.org/10.1145/3319535.3363207) | HE | ACM CCS |
| [Privacy-Preserving Distributed Machine Learning Based on Secret Sharing](https://doi.org/10.1007/978-3-030-41579-2_40) | MPC | ICICS |
| [QUOTIENT: Two-Party Secure Neural Network Training and Prediction](https://doi.org/10.1145/3319535.3339819) | 2PC | ACM CCS |
| [SecureNN: 3-Party Secure Computation for Neural Network Training](https://petsymposium.org/popets/2019/popets-2019-0035.php) · [Code](https://github.com/snwagh/securenn-public) | 3PC | PoPETs |
| [XONN: XNOR-based Oblivious Deep Neural Network Inference](https://www.usenix.org/conference/usenixsecurity19/presentation/riazi) | GC | USENIX Security |

[Back to years](#papers-by-year)

## 2018

| Paper | Method | Venue |
| :--- | :--- | :--- |
| [ABY3: A Mixed Protocol Framework for Machine Learning](https://eprint.iacr.org/2018/403) · [Code](https://github.com/ladnir/aby3) | 3PC | ACM CCS |
| [Chameleon: A Hybrid Secure Computation Framework for Machine Learning Applications](https://eprint.iacr.org/2017/1164) | MPC | AsiaCCS |
| [DeepSecure: Scalable Provably-Secure Deep Learning](https://arxiv.org/abs/1705.08963) | GC | DAC |
| [Gazelle: A Low Latency Framework for Secure Neural Network Inference](https://www.usenix.org/conference/usenixsecurity18/presentation/juvekar) | HE + GC | USENIX Security |

[Back to years](#papers-by-year)

## 2017

| Paper | Method | Venue |
| :--- | :--- | :--- |
| [MiniONN: Oblivious Neural Network Predictions via MiniONN Transformations](https://acmccs.github.io/papers/p619-liuA.pdf) | 2PC | ACM CCS |
| [SecureML: A System for Scalable Privacy-Preserving Machine Learning](https://eprint.iacr.org/2017/396) | 2PC | IEEE S&P |

[Back to years](#papers-by-year)

## 2016

| Paper | Method | Venue |
| :--- | :--- | :--- |
| [CryptoNets: Applying Neural Networks to Encrypted Data with High Throughput and Accuracy](https://proceedings.mlr.press/v48/gilad-bachrach16.html) · [Code](https://github.com/microsoft/CryptoNets) | HE | ICML |

[Back to years](#papers-by-year)

## 2015

| Paper | Method | Venue |
| :--- | :--- | :--- |
| [Machine Learning Classification over Encrypted Data](https://www.ndss-symposium.org/ndss2015/ndss-2015-programme/machine-learning-classification-over-encrypted-data/) | HE | NDSS |

[Back to years](#papers-by-year)
