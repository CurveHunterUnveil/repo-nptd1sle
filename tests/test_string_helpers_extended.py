"""Extended tests for string_helpers module covering remaining functions."""

from src.utils.string_helpers import (
    is_palindrome,
    reverse_words,
    snake_to_camel,
    strip_html_tags,
    word_count,
)


class TestSnakeToCamel:
    def test_basic(self):
        assert snake_to_camel("hello_world") == "helloWorld"

    def test_pascal_case(self):
        assert snake_to_camel("hello_world", pascal=True) == "HelloWorld"

    def test_single_word(self):
        assert snake_to_camel("hello") == "hello"

    def test_multiple_underscores(self):
        assert snake_to_camel("one_two_three") == "oneTwoThree"


class TestStripHtmlTags:
    def test_simple_tag(self):
        assert strip_html_tags("<p>Hello</p>") == "Hello"

    def test_nested_tags(self):
        assert strip_html_tags("<div><span>Text</span></div>") == "Text"

    def test_no_tags(self):
        assert strip_html_tags("plain text") == "plain text"

    def test_self_closing(self):
        assert strip_html_tags("line<br/>break") == "linebreak"


class TestWordCount:
    def test_simple(self):
        assert word_count("hello world") == 2

    def test_single_word(self):
        assert word_count("hello") == 1

    def test_multiple_spaces(self):
        assert word_count("  spaced   out  ") == 2


class TestReverseWords:
    def test_basic(self):
        assert reverse_words("hello world") == "world hello"

    def test_single_word(self):
        assert reverse_words("hello") == "hello"

    def test_three_words(self):
        assert reverse_words("one two three") == "three two one"


class TestIsPalindrome:
    def test_simple_palindrome(self):
        assert is_palindrome("racecar") is True

    def test_with_spaces(self):
        assert is_palindrome("race car") is True

    def test_mixed_case(self):
        assert is_palindrome("RaceCar") is True

    def test_not_palindrome(self):
        assert is_palindrome("hello") is False

    def test_with_punctuation(self):
        assert is_palindrome("A man, a plan, a canal: Panama") is True

    def test_empty_string(self):
        assert is_palindrome("") is True
