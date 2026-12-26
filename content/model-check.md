# Model check

Run 26 Dec 2026, 23:09 with `python tools/check_models.py`.

## google · `gemini-3.5-flash-lite`

| Check | Result |
|---|---|
| text | ✅ ready (1.1 s) |
| typed output | ✅ check_seats, SWE 363, repairs 0 (1.1 s) |
| Arabic message | ✅ calculate_gpa, MATH 208 (1.1 s) |
| tool call | ✅ check_seats {"course":"SWE 363"} (0.9 s) |
| tool result sent back | ✅ There are 2 open seats in SWE 363. (0.5 s) |
| temperature accepted | – not used by this model (by design) |
| usage | 5 calls · 308 tokens in · 85 tokens out |

## gemma · `gemma-4-31b-it`

| Check | Result |
|---|---|
| text | ❌ APITimeoutError: Request timed out. (32.7 s) |
| typed output | ❌ APITimeoutError: Request timed out. (62.7 s) |
| Arabic message | ❌ APITimeoutError: Request timed out. (33.1 s) |
| tool call | ✅ check_seats {"course":"SWE 363"} (24.1 s) |
| tool result sent back | ❌ APITimeoutError: Request timed out. (32.4 s) |
| temperature accepted | ❌ APITimeoutError: Request timed out. (62.3 s) |
| usage | 1 calls · 74 tokens in · 20 tokens out |

## claude · `claude-haiku-5-5`

| Check | Result |
|---|---|
| text | ✅ ready (1.2 s) |
| typed output | ✅ check_seats, SWE 363, repairs 0 (1.4 s) |
| Arabic message | ✅ calculate_gpa, MATH 208 (24.3 s) |
| tool call | ✅ check_seats {"course": "SWE 363"} (0.7 s) |
| tool result sent back | ✅ SWE 363 has 2 open seats. (0.6 s) |
| temperature accepted | – not used by this model (by design) |
| usage | 5 calls · 1,585 tokens in · 122 tokens out |

## Embeddings

✅ 2 vectors of 3072 numbers
