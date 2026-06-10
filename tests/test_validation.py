"""Comprehensive tests for validation module."""

from src.utils.validation import (
    is_strong_password,
    is_valid_credit_card,
    is_valid_email,
    is_valid_hex_color,
    is_valid_ipv4,
    is_valid_phone,
    is_valid_url,
    sanitize_filename,
)


class TestIsValidEmail:
    def test_valid_simple(self):
        assert is_valid_email("user@example.com") is True

    def test_valid_with_dots(self):
        assert is_valid_email("first.last@example.com") is True

    def test_valid_with_plus(self):
        assert is_valid_email("user+tag@example.com") is True

    def test_valid_subdomain(self):
        assert is_valid_email("user@sub.domain.com") is True

    def test_invalid_no_at(self):
        assert is_valid_email("userexample.com") is False

    def test_invalid_no_domain(self):
        assert is_valid_email("user@") is False

    def test_invalid_no_tld(self):
        assert is_valid_email("user@example") is False

    def test_invalid_spaces(self):
        assert is_valid_email("user @example.com") is False

    def test_invalid_empty(self):
        assert is_valid_email("") is False


class TestIsValidUrl:
    def test_valid_http(self):
        assert is_valid_url("http://example.com") is True

    def test_valid_https(self):
        assert is_valid_url("https://example.com") is True

    def test_valid_with_path(self):
        assert is_valid_url("https://example.com/path/to/page") is True

    def test_valid_with_query(self):
        assert is_valid_url("https://example.com?q=search") is True

    def test_invalid_no_scheme(self):
        assert is_valid_url("example.com") is False

    def test_invalid_ftp(self):
        assert is_valid_url("ftp://example.com") is False

    def test_invalid_empty(self):
        assert is_valid_url("") is False


class TestIsValidIpv4:
    def test_valid_localhost(self):
        assert is_valid_ipv4("127.0.0.1") is True

    def test_valid_all_zeros(self):
        assert is_valid_ipv4("0.0.0.0") is True

    def test_valid_max(self):
        assert is_valid_ipv4("255.255.255.255") is True

    def test_invalid_too_high(self):
        assert is_valid_ipv4("256.0.0.1") is False

    def test_invalid_too_few_octets(self):
        assert is_valid_ipv4("192.168.1") is False

    def test_invalid_too_many_octets(self):
        assert is_valid_ipv4("192.168.1.1.1") is False

    def test_invalid_leading_zeros(self):
        assert is_valid_ipv4("192.168.01.1") is False

    def test_invalid_non_numeric(self):
        assert is_valid_ipv4("abc.def.ghi.jkl") is False

    def test_invalid_negative(self):
        assert is_valid_ipv4("-1.0.0.0") is False


class TestIsValidHexColor:
    def test_valid_six_digit(self):
        assert is_valid_hex_color("#FF5733") is True

    def test_valid_three_digit(self):
        assert is_valid_hex_color("#F00") is True

    def test_valid_lowercase(self):
        assert is_valid_hex_color("#aabbcc") is True

    def test_invalid_no_hash(self):
        assert is_valid_hex_color("FF5733") is False

    def test_invalid_wrong_length(self):
        assert is_valid_hex_color("#FFFF") is False

    def test_invalid_chars(self):
        assert is_valid_hex_color("#GGGGGG") is False


class TestIsStrongPassword:
    def test_strong_password(self):
        assert is_strong_password("Str0ng!Pass") is True

    def test_too_short(self):
        assert is_strong_password("Aa1!") is False

    def test_no_uppercase(self):
        assert is_strong_password("weak1pass!") is False

    def test_no_lowercase(self):
        assert is_strong_password("WEAK1PASS!") is False

    def test_no_digit(self):
        assert is_strong_password("WeakPass!") is False

    def test_no_special(self):
        assert is_strong_password("Weak1Pass") is False

    def test_exactly_eight_chars(self):
        assert is_strong_password("Aa1!bbcc") is True


class TestIsValidCreditCard:
    def test_valid_visa(self):
        assert is_valid_credit_card("4111111111111111") is True

    def test_valid_with_spaces(self):
        assert is_valid_credit_card("4111 1111 1111 1111") is True

    def test_valid_with_dashes(self):
        assert is_valid_credit_card("4111-1111-1111-1111") is True

    def test_invalid_wrong_checksum(self):
        assert is_valid_credit_card("4111111111111112") is False

    def test_invalid_too_short(self):
        assert is_valid_credit_card("411111") is False

    def test_invalid_non_numeric(self):
        assert is_valid_credit_card("4111abcd11111111") is False

    def test_invalid_too_long(self):
        assert is_valid_credit_card("41111111111111111111") is False


class TestIsValidPhone:
    def test_valid_ten_digits(self):
        assert is_valid_phone("5551234567") is True

    def test_valid_with_dashes(self):
        assert is_valid_phone("555-123-4567") is True

    def test_valid_with_parens(self):
        assert is_valid_phone("(555) 123-4567") is True

    def test_valid_with_country_code(self):
        assert is_valid_phone("+1 555 123 4567") is True

    def test_invalid_too_short(self):
        assert is_valid_phone("55512") is False

    def test_invalid_letters(self):
        assert is_valid_phone("555-ABC-4567") is False


class TestSanitizeFilename:
    def test_simple_filename(self):
        assert sanitize_filename("hello.txt") == "hello.txt"

    def test_removes_special_chars(self):
        assert sanitize_filename('file<>:"/\\|?*.txt') == "file_.txt"

    def test_collapses_underscores(self):
        assert sanitize_filename("file<<<name.txt") == "file_name.txt"

    def test_strips_dots_and_spaces(self):
        assert sanitize_filename("  .hidden.  ") == "hidden"

    def test_empty_becomes_unnamed(self):
        assert sanitize_filename("...") == "unnamed"

    def test_preserves_safe_chars(self):
        assert sanitize_filename("my-file_2024.tar.gz") == "my-file_2024.tar.gz"
