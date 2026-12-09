import os


def get_api_key() -> str:
    return os.environ["SERVICE_API_KEY"]
