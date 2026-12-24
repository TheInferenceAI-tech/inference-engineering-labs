[![InferenceAI — Inference Engineering Labs](assets/banner.svg)](https://theinferenceai.tech)

# Inference Engineering Labs

[![Checks](https://github.com/TheInferenceAI-tech/inference-engineering-labs/actions/workflows/check.yml/badge.svg)](https://github.com/TheInferenceAI-tech/inference-engineering-labs/actions/workflows/check.yml) · **Python 3.11+** · **Standard library only** · [MIT](LICENSE)

Five CPU-only teaching labs for KV-cache accounting, serving metrics, token batching, INT8 quantization and LRU cache behavior.

**[Start learning](#quick-start)** · **[Curriculum](#curriculum)** · **[How to practice](#how-to-practice)** · **[Contribute](CONTRIBUTING.md)**

## Who this is for

Comfort with Python and basic arithmetic. These are models and accounting exercises, not GPU benchmarks. This repository contains written lecture notes and small runnable experiments. It is an initial focused course, with 5 shipped exercises; it does not claim a complete degree, production service, recorded-video series or hiring outcome.

## Quick start

```bash
git clone https://github.com/TheInferenceAI-tech/inference-engineering-labs.git
cd inference-engineering-labs
python3 check.py --list
python3 check.py --solutions
python3 -m examples.demo
```

No dependency installation or account is required. `--solutions` should print 5 `PASS` lines. The demo prints results from the first worked example in each lesson. These checks use tiny synthetic fixtures, not a model download, database, network call or GPU.

## Curriculum

![Learning path: cache memory, then measure latency, then batch & quantize](assets/learning-path.svg)


Each unit follows **understand → implement → test → explain**. Read in order or choose a unit whose prerequisites you can already demonstrate.

| Unit | Lecture and worked example | Exercise | Test contract |
|---|---|---|---|
| 01 | [Account for the KV cache](lessons/01-kv-cache-bytes.md) | [Implement](exercises/01_kv_cache_bytes.py) | [Cases](cases/01_kv_cache_bytes.json) |
| 02 | [Measure the user-visible request](lessons/02-latency-summary.md) | [Implement](exercises/02_latency_summary.py) | [Cases](cases/02_latency_summary.json) |
| 03 | [Batch by work as well as request count](lessons/03-pack-batches.md) | [Implement](exercises/03_pack_batches.py) | [Cases](cases/03_pack_batches.json) |
| 04 | [Quantization with an explicit error budget](lessons/04-symmetric-int8.md) | [Implement](exercises/04_symmetric_int8.py) | [Cases](cases/04_symmetric_int8.json) |
| 05 | [Cache policy is part of system behavior](lessons/05-cache-hit-rate.md) | [Implement](exercises/05_cache_hit_rate.py) | [Cases](cases/05_cache_hit_rate.json) |

## Explore these ideas on InferenceAI

These related pages extend the local material; the website exercises can have different inputs and test contracts.

- [Read KV cache fundamentals](https://theinferenceai.tech/blog/kv-cache-fundamentals)
- [Explore the Inference Field Guide](https://theinferenceai.tech/learn/inference-handbook)

## How to practice

1. Read the lecture and calculate its worked example before opening the reference.
2. Edit the corresponding file under `exercises/`. Fresh starters intentionally contain a TODO exception.
3. Run `python3 check.py --exercise 01` (replace `01` with the unit ID). A failing starter is expected; explain each failed case and implement the contract.
4. Add a counterexample or invariant, compare your approach with `reference.py`, and write down a limitation.

Use `python3 check.py --exercise 01 --file path/to/your_solution.py` for another local file. The checker imports and executes that file as normal Python; it is not a security sandbox. Public exercise tests are not hidden assessments or proof of general correctness.

## Verify the repository

```bash
python3 tools/check_repository.py
python3 -m unittest discover -s tests -v
python3 check.py --solutions
```

CI runs these contracts, mathematical/property checks, syntax checks and demos on Python 3.11 and 3.13. It uses hosted runners with read-only tokens. No credentials or paid provider are needed. See [maintenance and release policy](MAINTAINERS.md) and [changes](CHANGELOG.md).

## From a lab to a real system

These functions make assumptions visible. Before reuse, define numeric/input bounds, failure behavior, data and model versions, authorization, load, observability and deployment acceptance for your actual application. A passing small fixture is not a benchmark, independent technical review or production-readiness certificate.

## Continue learning

- [Choose your next track](https://github.com/TheInferenceAI-tech/ai-engineering-roadmap)
- [Learn on InferenceAI](https://theinferenceai.tech/learn/inference-handbook)
- [Explore all public learning repositories](https://github.com/TheInferenceAI-tech)

Original notes, reference code and synthetic fixtures are released under [MIT](LICENSE). Feedback and corrections are welcome through issues and pull requests. Current maintainer: [@harshalDharpure](https://github.com/harshalDharpure). Read [contributing](CONTRIBUTING.md), [community conduct](CODE_OF_CONDUCT.md) and [security reporting](SECURITY.md).
