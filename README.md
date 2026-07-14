The AI community faces a significant problem: Large Language Models (LLMs), notably Claude Code, often consume an excessive number of tokens—sometimes tens of thousands—before they even begin processing the actual user prompt. This "pre-prompt" token consumption is wasteful, leading to inflated computational costs and slower development cycles for engineers and organizations. It's akin to paying for a full meal before even ordering.

This prototype addresses the issue by implementing a "pre-flight" token check. Before sending a potentially large and expensive prompt to an LLM, we first estimate its token count using a local or a cheaper, faster model (in this demo, Google's `gemini-2.5-flash`). If the estimated token count exceeds a predefined threshold, the system can alert the developer, suggest modifications, or even automatically truncate/summarize the input. This proactive approach helps developers avoid unnecessary token consumption, saving resources and ensuring that expensive LLMs are only engaged when truly necessary and with optimized inputs.

To use:
1. Ensure you have a Google Cloud project with the Gemini API enabled and your `GEMINI_API_KEY` set as an environment variable.
2. Install dependencies: `pip install -r requirements.txt`
3. Run the script: `python main.py`
The output will show the estimated token count for a sample prompt before it's sent to the model.
