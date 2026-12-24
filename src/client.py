import os


def get_api_key() -> str:
    return os.getenv("SERVICE_API_KEY", "placeholder-key")
