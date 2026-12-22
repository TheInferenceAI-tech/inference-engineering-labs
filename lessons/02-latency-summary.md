# 02 · Measure the user-visible request

[Previous](./01-kv-cache-bytes.md) · [Course index](../README.md#curriculum) · [Next](./03-pack-batches.md)

**Prerequisites:** Comfort with Python and basic arithmetic. These are models and accounting exercises, not GPU benchmarks.

**Outcome:** Implement `latency_summary(requests)` and explain its assumptions.

Serving latency is a family of measurements. Time to first token is `first_token_time - arrival_time`. Average time per subsequent output token is `(end_time-first_token_time)/(output_tokens-1)` when at least two output tokens exist. These definitions deliberately distinguish the first response from the pace of continued generation.

For two requests arriving at zero, with first tokens at 100 and 200 ms and ends at 300 and 500 ms, each request in the fixture has TPOT 100 ms. Their TTFT values are 100 and 200 ms. This lab uses nearest-rank percentiles, so p50 is 100 and p95 is 200 for that two-element sample. Two samples do not establish a reliable production tail estimate.

Aggregate output-token throughput is total completed output tokens divided by the observation window from earliest arrival to latest end. Seven tokens over half a second gives fourteen tokens per second. Summing individual request token rates would answer a different question and could overstate system throughput under concurrency.

**Exercise.** Validate ordered nonnegative timestamps, positive output counts and a positive observation duration. Return the two TTFT percentiles, mean per-request TPOT and aggregate throughput. A one-token request has no subsequent-token interval and is excluded from TPOT; return `None` when no request has one.

These are synthetic timestamps, not benchmark measurements. A real benchmark needs a monotonic clock, declared load model, concurrency, input/output lengths, warmup, failure accounting and environment details. Per-request mean TPOT also hides individual inter-token pauses, which require token-level timestamp traces.

**Extension.** Construct two traces with equal average throughput but different first-token latency. Add cancelled and failed requests to a separate accounting policy. Decide whether offered load is open-loop or closed-loop before interpreting the observed queueing and tail behavior.

## Worked example

```python
from reference import latency_summary

result = latency_summary([{'arrival_ms': 0, 'first_token_ms': 100, 'end_ms': 300, 'output_tokens': 3}, {'arrival_ms': 0, 'first_token_ms': 200, 'end_ms': 500, 'output_tokens': 4}])
print(result)
# Expected (numeric values may be represented as floats):
# {'ttft_p50_ms': 100, 'ttft_p95_ms': 200, 'mean_tpot_ms': 100, 'output_tokens_per_second': 14}
```

## Build and check

Edit [`exercises/02_latency_summary.py`](../exercises/02_latency_summary.py). The starter intentionally raises `NotImplementedError`; a fresh starter is supposed to fail until you implement it.

```bash
python3 check.py --exercise 02
python3 check.py --solutions
```

The [public cases](../cases/02_latency_summary.json) make the contract inspectable. Passing them establishes only the tested behavior. Add your own edge cases and explain one limitation before considering the exercise complete. The [reference implementation](../reference.py) is available when you are ready to compare approaches.

## Source and further study

- [Primary documentation or supporting reference](https://docs.vllm.ai/en/latest/cli/bench/serve/)
- [Continue on InferenceAI](https://theinferenceai.tech/learn/inference-handbook)

The explanation and code here are original InferenceAI teaching material. Source links provide further reading; they are not affiliations, copied lectures, or evidence of independent approval.
