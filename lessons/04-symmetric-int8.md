# 04 · Quantization with an explicit error budget

[Previous](./03-pack-batches.md) · [Course index](../README.md#curriculum) · [Next](./05-cache-hit-rate.md)

**Prerequisites:** Comfort with Python and basic arithmetic. These are models and accounting exercises, not GPU benchmarks.

**Outcome:** Implement `symmetric_int8(values)` and explain its assumptions.

Quantization maps a wider numeric range onto a finite codebook. This teaching quantizer uses one symmetric scale for the entire input vector. Let `scale = max(abs(values))/127`. Quantize by rounding `value/scale` and clipping to `[-127,127]`; dequantize by multiplying the integer by the same scale.

For `[-2,0,2]`, scale is `2/127` and the integer values are `[-127,0,127]`. Those endpoints reconstruct exactly under the model. For `[0,1,2]`, one lies at 63.5 steps and Python's ties-to-even rounding chooses 64. Its reconstruction is `128/127`, so the approximation error is visible.

An all-zero vector receives scale one to avoid dividing by zero. The reference rejects nonfinite inputs and an empty sequence. It also rejects a positive magnitude whose computed scale underflows to zero; extremely small floating-point ranges require a deliberate numeric policy rather than an accidental division error.

**Exercise.** Return scale, integer codes and reconstructed values. Verify that codes stay within the chosen range and, for moderate finite inputs, absolute reconstruction error is at most roughly half a scale step. State the rounding convention rather than assuming every library or hardware instruction uses the same one.

This function returns Python lists. It does not pack an INT8 model, accelerate a matrix multiply, calibrate activations, or measure end-to-end output quality. One large outlier can enlarge the scale and reduce precision for small values. Per-channel/group scales and runtime kernels introduce additional storage and compatibility details.

**Extension.** Add an outlier to a vector and compare the reconstruction of its small values before and after. Separate tensor-level reconstruction error from task-level quality. Any claim of lower memory or faster serving must come from the deployed representation and actual runtime measurements.

## Worked example

```python
from reference import symmetric_int8

result = symmetric_int8([-2, 0, 2])
print(result)
# Expected (numeric values may be represented as floats):
# {'scale': 0.015748031496062992, 'quantized': [-127, 0, 127], 'dequantized': [-2, 0, 2]}
```

## Build and check

Edit [`exercises/04_symmetric_int8.py`](../exercises/04_symmetric_int8.py). The starter intentionally raises `NotImplementedError`; a fresh starter is supposed to fail until you implement it.

```bash
python3 check.py --exercise 04
python3 check.py --solutions
```

The [public cases](../cases/04_symmetric_int8.json) make the contract inspectable. Passing them establishes only the tested behavior. Add your own edge cases and explain one limitation before considering the exercise complete. The [reference implementation](../reference.py) is available when you are ready to compare approaches.

## Source and further study

- [Primary documentation or supporting reference](https://huggingface.co/docs/transformers/main/en/quantization/concept_guide)
- [Continue on InferenceAI](https://theinferenceai.tech/learn/inference-handbook)

The explanation and code here are original InferenceAI teaching material. Source links provide further reading; they are not affiliations, copied lectures, or evidence of independent approval.
