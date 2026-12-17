"""Provider-agnostic LLM client.

Phase 3 sends prompts through LiteLLM. The provider (Groq, Gemini, or Ollama)
comes from :func:`ask_your_data.config.get_settings`. Calls use JSON mode,
retries with backoff, and record token use and latency.
"""
