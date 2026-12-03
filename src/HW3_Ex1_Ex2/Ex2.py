
import re


def extract_emails(text: str) -> list[str]:
    """
    Extract all email addresses from a string.
    """
    pattern = r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b"

    return re.findall(pattern, text)


if __name__ == "__main__":
    s = """Hello from shubhamg199630@gmail.com to priya@yahoo.com
about the meeting @2PM"""

    emails = extract_emails(s)

    print("Original string:", s)
    print("Extracted emails:", emails)
