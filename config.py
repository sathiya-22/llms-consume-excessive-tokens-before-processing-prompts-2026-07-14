from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field, PositiveInt

class Config(BaseSettings):
    """
    Configuration settings for the LLM application.
    Reads environment variables and provides default values.
    """
    model_name: str = "gemini-2.5-flash"
    temperature: float = 0.1
    max_tokens: PositiveInt = 2048 # Ensure max_tokens is a positive integer
    api_key: str = Field(..., env="GEMINI_API_KEY") # Reads API key from GEMINI_API_KEY env var
    token_threshold: PositiveInt = 500 # Define a configurable token threshold

    model_config = SettingsConfigDict(
        env_file=".env",  # Optionally load variables from a .env file
        extra="ignore"    # Ignore extra environment variables not defined here
    )
