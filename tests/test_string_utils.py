from string_utils import reverse_string, is_palindrome, count_vowels


def test_reverse_string():
    assert reverse_string("hello") == "olleh"
    assert reverse_string("") == ""


def test_count_vowels():
    assert count_vowels("hello world") == 3
    assert count_vowels("xyz") == 0
