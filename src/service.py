def calculate_discount(price: float, discount_percent: float) -> float:
    """Calculates discounted price with boundary checks."""
    if price < 0:
        raise ValueError("Price cannot be negative")
    if not (0 <= discount_percent <= 100):
        raise ValueError("Discount percent must be between 0 and 100")
    return round(price * (1.0 - (discount_percent / 100.0)), 2)

def format_user_summary(user_name: str, email: str, role: str) -> str:
    """Formats user display string."""
    return f"{user_name} <{email}> - [{role.upper()}]"
