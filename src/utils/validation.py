"""Input validation utilities."""

__all__ = [
    "is_valid_email",
    "is_valid_url",
    "is_valid_ipv4",
    "is_valid_hex_color",
    "is_strong_password",
    "is_valid_credit_card",
    "is_valid_phone",
    "sanitize_filename",
]

import re


def is_valid_email(email: str) -> bool:
    """Validate an email address format."""
    pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
    return bool(re.match(pattern, email))


def is_valid_url(url: str) -> bool:
    """Validate a URL format (http/https)."""
    pattern = r"^https?://[^\s/$.?#].[^\s]*$"
    return bool(re.match(pattern, url))


def is_valid_ipv4(ip: str) -> bool:
    """Validate an IPv4 address."""
    parts = ip.split(".")
    if len(parts) != 4:
        return False
    for part in parts:
        try:
            num = int(part)
            if num < 0 or num > 255:
                return False
            if part != str(num):  # no leading zeros
                return False
        except ValueError:
            return False
    return True


def is_valid_hex_color(color: str) -> bool:
    """Validate a hex color code (#RGB or #RRGGBB)."""
    pattern = r"^#([0-9a-fA-F]{3}|[0-9a-fA-F]{6})$"
    return bool(re.match(pattern, color))


def is_strong_password(password: str) -> bool:
    """Check if a password meets strength requirements.

    Requirements: 8+ chars, uppercase, lowercase, digit, special char.
    """
    if len(password) < 8:
        return False
    if not re.search(r"[A-Z]", password):
        return False
    if not re.search(r"[a-z]", password):
        return False
    if not re.search(r"\d", password):
        return False
    if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        return False
    return True


def is_valid_credit_card(number: str) -> bool:
    """Validate a credit card number using the Luhn algorithm."""
    digits = number.replace(" ", "").replace("-", "")
    if not digits.isdigit() or len(digits) < 13 or len(digits) > 19:
        return False
    total = 0
    reverse_digits = digits[::-1]
    for i, d in enumerate(reverse_digits):
        n = int(d)
        if i % 2 == 1:
            n *= 2
            if n > 9:
                n -= 9
        total += n
    return total % 10 == 0


def is_valid_phone(phone: str) -> bool:
    """Validate a phone number (US format)."""
    cleaned = re.sub(r"[\s\-().+]", "", phone)
    if cleaned.startswith("1") and len(cleaned) == 11:
        cleaned = cleaned[1:]
    return len(cleaned) == 10 and cleaned.isdigit()


def sanitize_filename(filename: str) -> str:
    """Sanitize a filename by removing/replacing unsafe characters."""
    filename = re.sub(r'[<>:"/\\|?*]', "_", filename)
    filename = re.sub(r"_+", "_", filename)
    filename = filename.strip(". ")
    if not filename:
        return "unnamed"
    return filename
