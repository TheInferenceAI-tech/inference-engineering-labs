"""Original InferenceAI educational reference; see lesson limits before reuse."""
from __future__ import annotations

import math


def _number(value):
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError("Expected a finite number")
    if not math.isfinite(value):
        raise ValueError("Expected a finite number")
    return float(value)


def _integer(value, minimum=0):
    if isinstance(value, bool) or not isinstance(value, int) or value < minimum:
        raise ValueError(f"Expected an integer >= {minimum}")
    return value


def _numbers(values, nonempty=True):
    result = [_number(value) for value in values]
    if nonempty and not result:
        raise ValueError("Expected a nonempty sequence")
    return result

from collections import OrderedDict


def kv_cache_bytes(layers, kv_heads, head_dim, tokens, batch, bytes_per_value):
    for value in [layers, kv_heads, head_dim, batch, bytes_per_value]:
        _integer(value, 1)
    _integer(tokens)
    return 2 * layers * kv_heads * head_dim * tokens * batch * bytes_per_value


def latency_summary(requests):
    if not requests:
        raise ValueError("Need at least one completed request")
    ttft, tpot, arrivals, ends, total_tokens = [], [], [], [], 0
    for request in requests:
        arrival = _number(request.get("arrival_ms"))
        first = _number(request.get("first_token_ms"))
        end = _number(request.get("end_ms"))
        count = _integer(request.get("output_tokens"), 1)
        if arrival < 0 or first < arrival or end < first:
            raise ValueError("Timestamps must be ordered and nonnegative")
        arrivals.append(arrival)
        ends.append(end)
        ttft.append(first - arrival)
        total_tokens += count
        if count > 1:
            tpot.append((end - first) / (count - 1))
    duration_seconds = (max(ends) - min(arrivals)) / 1000
    if duration_seconds <= 0:
        raise ValueError("Measurement window must have positive duration")
    ordered = sorted(ttft)
    return {"ttft_p50_ms": ordered[math.ceil(.5 * len(ordered)) - 1], "ttft_p95_ms": ordered[math.ceil(.95 * len(ordered)) - 1], "mean_tpot_ms": math.fsum(tpot) / len(tpot) if tpot else None, "output_tokens_per_second": total_tokens / duration_seconds}


def pack_batches(lengths, max_tokens, max_items):
    _integer(max_tokens, 1)
    _integer(max_items, 1)
    for length in lengths:
        _integer(length, 1)
        if length > max_tokens:
            raise ValueError("An individual request exceeds the batch token budget")
    batches, current, tokens = [], [], 0
    for index, length in enumerate(lengths):
        if current and (tokens + length > max_tokens or len(current) == max_items):
            batches.append(current)
            current, tokens = [], 0
        current.append(index)
        tokens += length
    if current:
        batches.append(current)
    return batches


def symmetric_int8(values):
    values = _numbers(values)
    maximum = max(abs(value) for value in values)
    scale = maximum / 127 if maximum else 1.0
    if not scale:
        raise ValueError("Values are too small for this floating-point scale")
    quantized = [max(-127, min(127, round(value / scale))) for value in values]
    return {"scale": scale, "quantized": quantized, "dequantized": [value * scale for value in quantized]}


def cache_hit_rate(events, capacity):
    _integer(capacity)
    cache, hits = OrderedDict(), 0
    for key in events:
        if not isinstance(key, str) or not key:
            raise ValueError("Cache keys must be nonempty strings")
        if key in cache:
            hits += 1
            cache.move_to_end(key)
        elif capacity:
            cache[key] = None
            if len(cache) > capacity:
                cache.popitem(last=False)
    return {"hits": hits, "misses": len(events) - hits, "hit_rate": hits / len(events) if events else 0.0}
