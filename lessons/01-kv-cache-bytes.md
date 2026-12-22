# 01 · Account for the KV cache

[Course index](../README.md#curriculum) · [Next](./02-latency-summary.md)

**Prerequisites:** Comfort with Python and basic arithmetic. These are models and accounting exercises, not GPU benchmarks.

**Outcome:** Implement `kv_cache_bytes(layers, kv_heads, head_dim, tokens, batch, bytes_per_value)` and explain its assumptions.

Autoregressive attention retains keys and values for previous tokens. For a dense, uncompressed cache, its payload size is `2 * layers * kv_heads * head_dim * tokens * batch * bytes_per_value`. The leading two is for keys and values. Use key/value head count rather than query head count for grouped-query or multi-query attention.

With thirty-two layers, eight KV heads, head dimension 128, context length 2048, batch size four and two bytes per value, the payload is 1,073,741,824 bytes: one GiB. If all other assumptions remain fixed, doubling context or batch doubles this payload. A model-weight estimate alone can therefore understate memory needs for long-context serving.

This formula assumes equal cached lengths across the batch and the same KV shape in every layer. It excludes allocator fragmentation, reserved blocks, metadata, temporary activations, model weights, prefix-sharing rules, distributed sharding and runtime workspace. Actual device allocation must be measured using the chosen model/runtime configuration.

**Exercise.** Implement the payload calculation with integer counts. Permit zero cached tokens and require positive dimensions, batch and bytes per value. Test the one-GiB example independently by multiplying the factors. Explain which inputs change between standard multi-head attention and grouped-query attention.

This lab accepts integer bytes per value. Packed sub-byte formats need a different representation that handles grouping, scales, packing and alignment. Passing `0.5` as bytes per value is rejected rather than pretending a packed four-bit cache has no overhead. Architecture variants with different compressed representations also require a different model.

**Extension.** Build a capacity worksheet that adds separately measured weights, workspace and headroom. Compare predicted cache payload with actual allocated memory for a documented runtime later, using hardware you are authorized to test. Record configuration and uncertainty; do not present this arithmetic as a measured GPU capacity result.

## Worked example

```python
from reference import kv_cache_bytes

result = kv_cache_bytes(2, 2, 4, 8, 1, 2)
print(result)
# Expected (numeric values may be represented as floats):
# 512
```

## Build and check

Edit [`exercises/01_kv_cache_bytes.py`](../exercises/01_kv_cache_bytes.py). The starter intentionally raises `NotImplementedError`; a fresh starter is supposed to fail until you implement it.

```bash
python3 check.py --exercise 01
python3 check.py --solutions
```

The [public cases](../cases/01_kv_cache_bytes.json) make the contract inspectable. Passing them establishes only the tested behavior. Add your own edge cases and explain one limitation before considering the exercise complete. The [reference implementation](../reference.py) is available when you are ready to compare approaches.

## Source and further study

- [Primary documentation or supporting reference](https://huggingface.co/docs/transformers/main/en/kv_cache)
- [Continue on InferenceAI](https://theinferenceai.tech/learn/inference-handbook)

The explanation and code here are original InferenceAI teaching material. Source links provide further reading; they are not affiliations, copied lectures, or evidence of independent approval.
