# Contributing a paper

[Reading list](README.md) · [Implementations](RESOURCES.md)

A paper belongs here when a cryptographic protocol directly protects an input, an intermediate value or model parameters during ML training, fine-tuning or inference.

For example, a paper on homomorphic evaluation of attention qualifies. A general matrix multiplication protocol that mentions transformers only as motivation falls outside the scope. For federated learning, look for an actual cryptographic operation on model updates, such as encrypted LoRA aggregation.

We focus on MPC, its building blocks (including secret sharing, garbled circuits and function secret sharing), HE and hybrid protocols. Work solely on differential privacy, trusted hardware, privacy attacks or verification is outside the scope.

## Add an entry

1. Check the official publication record. Use the conference year or journal issue year, even if a preprint appeared earlier. If the program is pending, link the paper and an author's public listing that names the venue and year. Mark the venue as *forthcoming per authors* until the conference confirms it. Omit submissions under review.
2. Edit [README.md](README.md) directly. Add one row in alphabetical order under the year. Use the published title as the link and identify the main cryptographic method.
3. In the pull request, link the publication record and briefly explain which part of the model computation the protocol protects.

```markdown
| [Full paper title](https://example.org/paper) | MPC + HE | ACM CCS |
```

For a new year, follow the same table format and add the year to the navigation at the top. No build step is needed.

Questions are welcome at [dongyecho@gmail.com](mailto:dongyecho@gmail.com).
