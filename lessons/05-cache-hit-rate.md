# 05 · Cache policy is part of system behavior

[Previous](./04-symmetric-int8.md) · [Course index](../README.md#curriculum)

**Prerequisites:** Comfort with Python and basic arithmetic. These are models and accounting exercises, not GPU benchmarks.

**Outcome:** Implement `cache_hit_rate(events, capacity)` and explain its assumptions.

A cache is useful when requests reuse work, but its hit rate depends on key design, capacity and eviction policy. This lab simulates a least-recently-used cache with a capacity measured in number of keys. Accessing a cached key is a hit and moves it to the most-recent position. Inserting a new key at capacity evicts the least-recent key.

For events `a,b,a,c,a` and capacity two, the third and fifth events hit. The result is two hits, three misses and a hit rate of `0.4`. Under `a,b,a,c,b`, the last `b` misses because it was evicted when `c` arrived. This distinguishes LRU from a policy that does not refresh recency on a hit.

Capacity zero explicitly disables storage. Every event then misses, including repeated keys. An empty event sequence reports zero hits and zero misses, with hit rate zero by reporting convention. Neither case should lead to division by zero.

**Exercise.** Implement the recency updates and validate nonempty string keys and nonnegative capacity. Test an event sequence that distinguishes FIFO from LRU. Explain why a higher hit rate does not by itself prove lower p95 latency or reduced cost when cache bookkeeping and misses have different costs.

These keys are opaque educational strings. Real cache keys must include the model/tokenizer version, relevant generation settings, document revision and tenant/permission boundary where applicable. Sharing cached private content across unauthorized users is a data isolation failure. A prefix cache is also different from a full-response cache and needs its own correctness contract.

**Extension.** Simulate byte-weighted entries and a tenant namespace. Define invalidation after a document update, then test that an old answer cannot be returned for the new version. Measure correctness, hit rate and latency separately.

## Worked example

```python
from reference import cache_hit_rate

result = cache_hit_rate(['a', 'b', 'a', 'c', 'a'], 2)
print(result)
# Expected (numeric values may be represented as floats):
# {'hits': 2, 'misses': 3, 'hit_rate': 0.4}
```

## Build and check

Edit [`exercises/05_cache_hit_rate.py`](../exercises/05_cache_hit_rate.py). The starter intentionally raises `NotImplementedError`; a fresh starter is supposed to fail until you implement it.

```bash
python3 check.py --exercise 05
python3 check.py --solutions
```

The [public cases](../cases/05_cache_hit_rate.json) make the contract inspectable. Passing them establishes only the tested behavior. Add your own edge cases and explain one limitation before considering the exercise complete. The [reference implementation](../reference.py) is available when you are ready to compare approaches.

## Source and further study

- [Primary documentation or supporting reference](https://docs.python.org/3/library/collections.html#collections.OrderedDict)
- [Continue on InferenceAI](https://theinferenceai.tech/learn/inference-handbook)

The explanation and code here are original InferenceAI teaching material. Source links provide further reading; they are not affiliations, copied lectures, or evidence of independent approval.
