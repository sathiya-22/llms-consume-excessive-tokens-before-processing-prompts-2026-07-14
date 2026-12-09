import pytest
from src.token_truncator import truncate_prompt

class DummyTokenResponse:
    def __init__(self, total):
        self.total_tokens = total

class DummyModel:
    def __init__(self, token_counts):
        """
        token_counts: dict mapping prompt string to token count
        """
        self.token_counts = token_counts

    def count_tokens(self, prompt):
        # Return the predefined token count or default to length of prompt
        count = self.token_counts.get(prompt, len(prompt))
        return DummyTokenResponse(count)

def test_truncate_prompt_when_exceeds_threshold():
    prompt = "a" * 1000  # 1000 characters
    # Simulate that each character counts as one token
    model = DummyModel({prompt: 1000})
    max_tokens = 500
    truncated = truncate_prompt(prompt, max_tokens, model)
    # Since the dummy model reports 1000 tokens, truncation should happen
    assert len(truncated) == max_tokens
    assert truncated == prompt[:max_tokens]

def test_truncate_prompt_when_within_threshold():
    prompt = "short prompt"
    model = DummyModel({prompt: 5})
    max_tokens = 500
    truncated = truncate_prompt(prompt, max_tokens, model)
    # No truncation expected
    assert truncated == prompt
