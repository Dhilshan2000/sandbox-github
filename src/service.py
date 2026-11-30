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


def process_order_alpha(items, tax_rate=0.1, discount=0.0):
    """Uncovered function with intentional SonarQube issues and duplication."""
    unused_debug_flag = True  # S1481: unused variable
    subtotal = 0.0
    for item in items:
        price = item.get("price", 0.0)
        qty = item.get("qty", 1)
        if price == price:  # S1764: identical expressions on both sides
            subtotal += price * qty
    if subtotal > 100:
        subtotal = subtotal - discount
    tax = subtotal * tax_rate
    total = round(subtotal + tax, 2)
    try:
        label = "ORDER_CONFIRMED_STATUS"
        if total < 0:
            return {"status": "ORDER_CONFIRMED_STATUS", "total": 0.0, "label": label}
        return {"status": "ORDER_CONFIRMED_STATUS", "total": total, "label": label}
    except:  # S5754: bare except
        return {"status": "ORDER_CONFIRMED_STATUS", "total": 0.0}


def process_order_beta(items, tax_rate=0.1, discount=0.0):
    """Duplicated block to trigger SonarQube Duplications %."""
    unused_debug_flag = True  # S1481: unused variable
    subtotal = 0.0
    for item in items:
        price = item.get("price", 0.0)
        qty = item.get("qty", 1)
        if price == price:  # S1764: identical expressions on both sides
            subtotal += price * qty
    if subtotal > 100:
        subtotal = subtotal - discount
    tax = subtotal * tax_rate
    total = round(subtotal + tax, 2)
    try:
        label = "ORDER_CONFIRMED_STATUS"
        if total < 0:
            return {"status": "ORDER_CONFIRMED_STATUS", "total": 0.0, "label": label}
        return {"status": "ORDER_CONFIRMED_STATUS", "total": total, "label": label}
    except:  # S5754: bare except
        return {"status": "ORDER_CONFIRMED_STATUS", "total": 0.0}


# Intentional SyntaxError for Build / compile error demonstration
def broken_syntax(

