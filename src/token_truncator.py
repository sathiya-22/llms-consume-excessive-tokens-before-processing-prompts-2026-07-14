import textwrap

def truncate_prompt(prompt, max_tokens, model):
    token_count_response = model.count_tokens(prompt)
    estimated_tokens = token_count_response.total_tokens

    if estimated_tokens > max_tokens:
        # Truncate the prompt to the maximum allowed tokens
        truncated_prompt = prompt[:max_tokens]
        return truncated_prompt
    else:
        return prompt
