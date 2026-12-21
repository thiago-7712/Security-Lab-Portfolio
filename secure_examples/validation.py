from decimal import Decimal, InvalidOperation


def to_minor_units(value: str | int | Decimal) -> int:
    """Convert a positive decimal amount into integer minor units."""
    if isinstance(value, (bool, float)):
        raise TypeError("Use a string, integer, or Decimal value.")
    if not isinstance(value, (str, int, Decimal)):
        raise TypeError("Unsupported value type.")

    try:
        amount = Decimal(value)
    except (InvalidOperation, ValueError):
        raise ValueError("Invalid decimal value.") from None

    if not amount.is_finite() or amount <= 0:
        raise ValueError("Value must be finite and positive.")
    if amount.as_tuple().exponent < -2:
        raise ValueError("At most two decimal places are supported.")

    return int(amount * 100)
