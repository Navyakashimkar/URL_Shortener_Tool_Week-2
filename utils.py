import uuid
from urllib.parse import urlparse


def is_valid_url(url):
    """Check if the URL format is valid."""
    try:
        parsed = urlparse(url)
        return parsed.scheme in ["http", "https"] and bool(parsed.netloc)
    except Exception:
        return False


def generate_slug(length=7):
    """
    Generate a random short slug using UUID.
    Example: 9f2a1bc
    """
    raw = uuid.uuid4().hex
    return raw[:length]
