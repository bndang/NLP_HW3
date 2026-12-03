
import re


def extract_numbers(text: str) -> list[str]:
    """
    Extract all consecutive digit sequences from a string.
    """
    return re.findall(r"\d+", text)


if __name__ == "__main__":
    s = "My 2 favourite numbers are 8 and 25. My mobile is 0912203062"

    numbers = extract_numbers(s)

    print("Original string:", s)
    print("Extracted numbers:", numbers)
