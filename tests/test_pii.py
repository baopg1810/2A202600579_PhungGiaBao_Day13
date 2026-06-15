import pytest

from app.pii import hash_user_id, scrub_text, summarize_text


def test_scrub_email() -> None:
    out = scrub_text("Email me at student@vinuni.edu.vn")
    assert "student@" not in out
    assert "REDACTED_EMAIL" in out


@pytest.mark.parametrize(
    ("text", "marker"),
    [
        ("Call me at 0987654321", "REDACTED_PHONE_VN"),
        ("Call me at 090 123 4567", "REDACTED_PHONE_VN"),
        ("Call me at +84.90.123.4567", "REDACTED_PHONE_VN"),
        ("CCCD: 001234567890", "REDACTED_CCCD"),
        ("Card: 4111 1111 1111 1111", "REDACTED_CREDIT_CARD"),
        ("Passport: B1234567", "REDACTED_PASSPORT"),
        ("Địa chỉ: 123 Nguyễn Trãi, Hà Nội", "REDACTED_ADDRESS"),
        ("Address: 12 Main Street", "REDACTED_ADDRESS"),
    ],
)
def test_scrub_supported_pii(text: str, marker: str) -> None:
    out = scrub_text(text)

    assert marker in out
    assert text.split(":")[-1].strip() not in out


def test_does_not_scrub_unrelated_numbers() -> None:
    assert scrub_text("Latency is 1234 ms and request count is 98765") == (
        "Latency is 1234 ms and request count is 98765"
    )


def test_summarize_text_scrubs_before_truncating() -> None:
    out = summarize_text("Contact student@vinuni.edu.vn for support", max_len=30)

    assert "student@" not in out
    assert "REDACTED_EMAIL" in out


def test_hash_user_id_is_stable_and_does_not_expose_input() -> None:
    first = hash_user_id("student-01")
    second = hash_user_id("student-01")

    assert first == second
    assert len(first) == 12
    assert "student-01" not in first
