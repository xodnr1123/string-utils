"""Small collection of string utility functions."""


def reverse_string(text: str) -> str:
    """Return the reverse of the given string."""
    return text[::-1]


def is_palindrome(text: str) -> bool:
    """Return True if the string reads the same forwards and backwards."""
    normalized = text.lower().replace(" ", "")
    return normalized == normalized[::-1]


def count_vowels(text: str) -> int:
    """Return the number of vowels (a, e, i, o, u) in the string."""
    return sum(1 for ch in text.lower() if ch in "aeiou")
