# MPC and HE frameworks

[Research papers](README.md#papers-by-year) · [MPC](#multi-party-computation) · [HE](#homomorphic-encryption) · [Contribute](CONTRIBUTING.md#frameworks-and-code)

These frameworks and libraries support multiple workloads. For a specific paper, look for **Code** beside its title in the [reading list](README.md#papers-by-year).

## Multi-party computation

### Machine learning

| Project | What you can do | Start here |
| :--- | :--- | :--- |
| [SecretFlow](https://github.com/secretflow/secretflow) · [SPU](https://github.com/secretflow/spu) | Run JAX models on secret shares with SPU or use the estimators in [SML](https://github.com/secretflow/sml). | [Regression, trees and neural networks](https://github.com/secretflow/spu/tree/main/examples/python/ml) |
| [EzPC](https://github.com/mpc-msri/EzPC) | Compile neural networks for secure inference or run GPU protocols based on function secret sharing. | [SCI for two-party inference](https://github.com/mpc-msri/EzPC/tree/master/SCI) |
| [FATE](https://github.com/FederatedAI/FATE) | Train models across organizations using MPC and HE, including when each party holds different features. | [SecureBoost walkthrough](https://github.com/FederatedAI/FATE/blob/master/doc/2.0/fate/quick_start.md) |
| [TF Encrypted](https://github.com/tf-encrypted/tf-encrypted) | Train and evaluate models using a TensorFlow and Keras interface. | [Secure aggregation](https://github.com/tf-encrypted/tf-encrypted/tree/master/examples/application/federated-learning) |
| [CrypTen](https://github.com/facebookresearch/CrypTen) *(archived)* | Reproduce MPC experiments with encrypted tensors and a PyTorch-style API. | [Neural network training](https://github.com/facebookresearch/CrypTen/blob/main/tutorials/Tutorial_7_Training_an_Encrypted_Neural_Network.ipynb) |

### Protocol libraries

| Project | What you can do | Start here |
| :--- | :--- | :--- |
| [MP-SPDZ](https://github.com/data61/MP-SPDZ) | Compare protocols and adversary models using the same program in a Python-based language. | [MNIST training](https://github.com/data61/MP-SPDZ/blob/master/Programs/Source/mnist_A.mpc) |
| [ABY](https://github.com/encryptogroup/ABY) | Combine arithmetic sharing, Boolean sharing and Yao circuits in two-party C++ programs. | [Inner product](https://github.com/encryptogroup/ABY/tree/public/src/examples/innerproduct) |
| [EMP-toolkit](https://github.com/emp-toolkit/emp-tool) | Build C++ circuits and evaluate them with a garbled-circuit backend such as EMP-sh2pc. | [Two-party example](https://github.com/emp-toolkit/emp-sh2pc#usage) |
| [FRESCO](https://github.com/aicis/fresco) | Write secure computations in Java and run them with different protocol suites. | [Distance computation](https://github.com/aicis/fresco/tree/master/demos/distance) |
| [MOTION](https://github.com/encryptogroup/MOTION) | Mix arithmetic and Boolean protocols in C++ across multiple parties. | [Protocol tutorials](https://github.com/encryptogroup/MOTION/tree/dev/src/examples/tutorial) |
| [MPyC](https://github.com/lschoe/mpyc) | Prototype with secret-shared Python numbers and arrays. | [Vectorized CNN inference](https://github.com/lschoe/mpyc/blob/master/demos/np_cnnmnist.py) |

## Homomorphic encryption

### Machine learning

| Project | What you can do | Start here |
| :--- | :--- | :--- |
| [Concrete ML](https://github.com/zama-ai/concrete-ml) | Compile quantized models for FHE inference with scikit-learn and PyTorch interfaces. | [Model examples](https://github.com/zama-ai/concrete-ml/blob/main/docs/tutorials/ml_examples.md) |
| [IBM HElayers](https://github.com/IBM/helayers) | Run encrypted neural networks with the Python or C++ SDK. | [SDK setup](https://github.com/IBM/helayers#usage) |
| [TenSEAL](https://github.com/OpenMined/TenSEAL) | Implement encrypted tensor operations in Python on top of Microsoft SEAL. | [Logistic regression and CNN notebooks](https://github.com/OpenMined/TenSEAL/tree/main/tutorials) |

### Libraries and compilers

| Project | What you can do | Start here |
| :--- | :--- | :--- |
| [Microsoft SEAL](https://github.com/microsoft/SEAL) | Use BFV or BGV for integers and CKKS for approximate real arithmetic in C++ or .NET. | [CKKS basics](https://github.com/microsoft/SEAL/blob/main/native/examples/5_ckks_basics.cpp) |
| [OpenFHE](https://github.com/openfheorg/openfhe-development) | Implement packed arithmetic, bootstrapping and switching between HE schemes in C++. | [Real-valued arithmetic](https://github.com/openfheorg/openfhe-development/blob/main/src/pke/examples/simple-real-numbers.cpp) |
| [Concrete](https://github.com/zama-ai/concrete) | Compile Python functions on integers into FHE circuits. | [Compiler example](https://github.com/zama-ai/concrete#a-simple-example) |
| [HElib](https://github.com/homenc/HElib) | Experiment with BGV and CKKS ciphertext operations in C++. | [CKKS tutorials](https://github.com/homenc/HElib/tree/master/examples) |
| [HEonGPU](https://github.com/enCRYPTON-labs/HEonGPU) | Accelerate encrypted arithmetic and bootstrapping with CUDA. | [GPU examples](https://github.com/enCRYPTON-labs/HEonGPU/tree/main/example) |
| [Lattigo](https://github.com/tuneinsight/lattigo) | Implement encrypted polynomial approximations and multiparty HE in Go. | [Sigmoid and bootstrapping](https://github.com/tuneinsight/lattigo/tree/main/examples) |
| [TFHE](https://github.com/tfhe/tfhe) | Study the original C/C++ implementation of bootstrapped Boolean gates. | [NAND circuit](https://github.com/tfhe/tfhe/blob/master/src/test/test-gate-bootstrapping.cpp) |
| [TFHE-rs](https://github.com/zama-ai/tfhe-rs) | Compute on encrypted integers and Booleans in Rust with programmable bootstrapping. | [Encrypted integer example](https://github.com/zama-ai/tfhe-rs#a-simple-example) |

[Back to frameworks](#mpc-and-he-frameworks) · [Back to papers](README.md#papers-by-year)
