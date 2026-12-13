import re


def clean_email(text):
    """Mask potentially sensitive information in email text."""

    text = str(text).lower()

    # Replace URLs
    text = re.sub(
        r"https?://[^\s<>\"']+|www\.[^\s<>\"']+",
        " urltoken ",
        text
    )

    # Replace email addresses
    text = re.sub(
        r"\b[\w.%+-]+@[\w.-]+\.[a-z]{2,}\b",
        " emailtoken ",
        text
    )

    # Replace common phone number formats
    text = re.sub(
        r"(?<!\w)(?:\+?1[-.\s]?)?"
        r"(?:\(\d{3}\)|\d{3})[-.\s]?"
        r"\d{3}[-.\s]?\d{4}(?!\w)",
        " phonetoken ",
        text
    )
    
    # Replace long numeric identifiers
    text = re.sub(
        r"\d{7,}",
        " numbertoken ",
        text
    )

    # Normalize whitespace
    text = re.sub(r"\s+", " ", text).strip()

    return text