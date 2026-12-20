"""Small exercises for Python fundamentals."""


def describe_number(number: int) -> str:
    """Return whether a number is positive, negative, or zero."""
    if number > 0:
        return "positive"
    if number < 0:
        return "negative"
    return "zero"


if __name__ == "__main__":
    for value in (7, 0, -3):
        print(f"{value}: {describe_number(value)}")
