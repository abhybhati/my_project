from functools import lru_cache
from .cyberark import get_secret

@lru_cache(maxsize=10)
def get_cached_secret(name):
    return get_secret(name)
