"""Lesson 01: hashing.

A hash function turns any text into a fixed-size fingerprint.
Bitcoin uses SHA-256, which always returns 64 hex characters.
"""

import hashlib


def sha256(text: str) -> str:
    """Return the SHA-256 fingerprint of `text` as 64 hex characters."""
    return hashlib.sha256(text.encode()).hexdigest()
