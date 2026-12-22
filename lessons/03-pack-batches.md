# 03 · Batch by work as well as request count

[Previous](./02-latency-summary.md) · [Course index](../README.md#curriculum) · [Next](./04-symmetric-int8.md)

**Prerequisites:** Comfort with Python and basic arithmetic. These are models and accounting exercises, not GPU benchmarks.

**Outcome:** Implement `pack_batches(lengths, max_tokens, max_items)` and explain its assumptions.

A fixed request-count limit does not fix a batch's work. Two short prompts and two long prompts can have very different compute and memory costs. This exercise models batching with both a total token budget and an item-count limit.

Walk the requests in arrival order. If adding the next request would exceed either limit, emit the current batch and start another. Return request indices rather than copied payloads. For lengths `[4,3,5,1]`, token budget seven and item limit two, batches are `[[0,1],[2,3]]`: each preserves order and respects both limits.

This is next-fit packing. It does not reorder work to fill spare capacity, split requests, schedule decode iterations, account for padding, or implement a continuously batched inference server. An individual request larger than the budget is rejected; silently accepting it would break the central admission invariant.

**Exercise.** Implement the two bounds and verify that flattening the batch indices reproduces every input index exactly once. Check an empty queue, a request exactly equal to the token limit, an oversized request and an item limit of one. Reject zero or negative request lengths in this contract.

Token totals are still a model of work. Depending on the runtime, maximum padded length, prefill/decode mix, cached prefixes and KV state can dominate actual resource usage. A production scheduler also needs fairness, deadline handling, cancellation and overload behavior. A packing heuristic by itself does not establish latency or throughput improvements.

**Extension.** Compare ordered next-fit with a size-sorted policy on a synthetic queue. Record utilization and waiting-order changes. Explain why sorting can disadvantage an old long request, and propose a maximum-wait rule. Benchmark a real runtime only after specifying hardware and quality constraints.

## Worked example

```python
from reference import pack_batches

result = pack_batches([4, 3, 5, 1], 7, 2)
print(result)
# Expected (numeric values may be represented as floats):
# [[0, 1], [2, 3]]
```

## Build and check

Edit [`exercises/03_pack_batches.py`](../exercises/03_pack_batches.py). The starter intentionally raises `NotImplementedError`; a fresh starter is supposed to fail until you implement it.

```bash
python3 check.py --exercise 03
python3 check.py --solutions
```

The [public cases](../cases/03_pack_batches.json) make the contract inspectable. Passing them establishes only the tested behavior. Add your own edge cases and explain one limitation before considering the exercise complete. The [reference implementation](../reference.py) is available when you are ready to compare approaches.

## Source and further study

- [Primary documentation or supporting reference](https://docs.vllm.ai/en/latest/serving/engine_args/)
- [Continue on InferenceAI](https://theinferenceai.tech/learn/inference-handbook)

The explanation and code here are original InferenceAI teaching material. Source links provide further reading; they are not affiliations, copied lectures, or evidence of independent approval.
