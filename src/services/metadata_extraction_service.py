import re

EMAIL_REGEX = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"
PHONE_REGEX = (
    r"(?:\+\d{1,3}[\s-]?)?"
    r"(?:\(?\d{3,5}\)?[\s-]?)?"
    r"\d{5,12}"
)


def extract_email(text: str) -> list[str]:
    return re.findall(EMAIL_REGEX, text)


def extract_phone(text: str) -> list[str]:
    return re.findall(PHONE_REGEX, text)


def extract_metadata(text: str) -> dict[str, str | None]:
    emails = extract_email(text)
    phones = extract_phone(text)

    return {
        "email": emails[0] if emails else None,
        "phone": phones[0] if phones else None,
        "resume_text": text,
    }
