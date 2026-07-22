2026-07-22: Made the `TOKEN_THRESHOLD` configurable via `config.py` and applied `PositiveInt` validation to `max_tokens` and `token_threshold`.
* 2026-07-22: Implemented automatic prompt truncation when the estimated token count exceeds the predefined threshold, reducing unnecessary token consumption and improving efficiency.
