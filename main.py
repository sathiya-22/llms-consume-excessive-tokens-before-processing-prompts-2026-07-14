import os
import google.generativeai as genai
from config import Config
import textwrap

def main():
    # 1. Load configuration from config.py and environment variables
    config = Config()

    # 2. Configure the generative AI model with the API key
    # The API key is loaded from the environment variable GEMINI_API_KEY via Config
    genai.configure(api_key=config.api_key)

    # 3. Initialize the model with specified parameters
    model = genai.GenerativeModel(
        model_name=config.model_name,
        generation_config={
            "temperature": config.temperature,
            "max_output_tokens": config.max_tokens,
        }
    )

    # 4. Define a sample prompt that might be excessively long
    # This example demonstrates a common scenario where extensive context or code is pasted
    long_prompt_part1 = """
    You are an expert Python developer. Analyze the following Python code snippet,
    identify any potential bugs, performance bottlenecks, or areas for improvement.
    Provide a refactored version of the code that addresses these issues,
    along with a brief explanation for each change.

    Consider edge cases, best practices, and Pythonic idioms.
    """

    long_code_example = """
import requests
import json
import time

def fetch_data_from_api(url, retries=3, delay=1):
    for i in range(retries):
        try:
            response = requests.get(url, timeout=5)
            response.raise_for_status() # Raise HTTPError for bad responses (4xx or 5xx)
            return response.json()
        except requests.exceptions.HTTPError as e:
            print(f"HTTP Error: {e} - Retrying in {delay} seconds...")
            time.sleep(delay)
        except requests.exceptions.ConnectionError as e:
            print(f"Connection Error: {e} - Retrying in {delay} seconds...")
            time.sleep(delay)
        except requests.exceptions.Timeout as e:
            print(f"Timeout Error: {e} - Retrying in {delay} seconds...")
            time.sleep(delay)
        except requests.exceptions.RequestException as e:
            print(f"An unexpected request error occurred: {e} - Retrying in {delay} seconds...")
            time.sleep(delay)
        except json.JSONDecodeError as e:
            print(f"JSON Decode Error: {e} - Retrying in {delay} seconds...")
            time.sleep(delay)
    print(f"Failed to fetch data from {url} after {retries} attempts.")
    return None

def process_data(data):
    if not data:
        return []
    processed_items = []
    for item in data.get('items', []):
        if item.get('status') == 'active':
            processed_items.append({
                'id': item.get('id'),
                'name': item.get('name').upper(),
                'created_at': item.get('created_at')
            })
    return processed_items

def main_workflow():
    api_endpoint = "https://api.example.com/data" # Placeholder URL
    raw_data = fetch_data_from_api(api_endpoint)
    if raw_data:
        final_data = process_data(raw_data)
        print("Processed Data:")
        for item in final_data:
            print(item)
    else:
        print("No data to process.")

if __name__ == "__main__":
    main_workflow()
"""
    long_prompt_part2 = """
    Specifically, focus on:
    - Error handling robustness.
    - Readability and maintainability.
    - Potential for asynchronous operations if applicable (though keep it synchronous for now).
    - Resource management (e.g., session handling for requests).
    - Any redundant code or opportunities for simplification.
    """

    full_prompt = long_prompt_part1 + "\n```python\n" + long_code_example + "\n```\n" + long_prompt_part2

    print(f"--- LLM Pre-flight Token Check ({config.model_name}) ---")
    print("\nOriginal Prompt Content (first 200 chars):")
    print(textwrap.fill(full_prompt[:200] + "...", width=80))

    # 5. Perform token counting *before* sending the request to the LLM
    try:
        token_count_response = model.count_tokens(full_prompt)
        estimated_tokens = token_count_response.total_tokens
        print(f"\nEstimated input tokens: {estimated_tokens}")

        # Define a hypothetical token threshold for demonstration purposes
        TOKEN_THRESHOLD = 500

        if estimated_tokens > TOKEN_THRESHOLD:
            print(f"WARNING: Input exceeds token threshold ({TOKEN_THRESHOLD}).")
            print("Consider summarizing, truncating, or refining your prompt to reduce costs and improve efficiency.")
            # In a real application, one might implement:
            # - Automatic prompt truncation or summarization
            # - User confirmation before proceeding with an expensive prompt
            # - Aborting the request to prevent excessive token consumption
        else:
            print("Input token count is within acceptable limits.")

        # 6. Send the prompt to the model (only if deemed acceptable in a real scenario)
        print("\n--- Sending prompt to LLM ---")
        print("Generating response (this might take a moment)...")
        response = model.generate_content(full_prompt)

        # 7. Print the model's response and actual output token count
        print("\n--- LLM Response ---")
        print(textwrap.fill(response.text, width=80))
        print(f"\nActual output tokens: {model.count_tokens(response.text).total_tokens}")

    except Exception as e:
        print(f"\nAn error occurred: {e}")
        print("Please ensure your GEMINI_API_KEY is correctly set and the model is accessible.")

if __name__ == "__main__":
    main()
