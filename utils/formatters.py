def format_brl(value: float) -> str:
    if value is None or (hasattr(value, '__class__') and value.__class__.__name__ == 'float' and str(value) == 'nan'):
        return "N/A"
    try:
        return f"R$ {value:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
    except (TypeError, ValueError):
        return "N/A"


def format_pct(value: float) -> str:
    if value is None:
        return "N/A"
    try:
        import math
        if math.isnan(value):
            return "N/A"
        sign = "+" if value >= 0 else ""
        return f"{sign}{value:.1f}%".replace(".", ",")
    except (TypeError, ValueError):
        return "N/A"


def format_volume(value: float) -> str:
    if value is None:
        return "N/A"
    try:
        import math
        if math.isnan(value):
            return "N/A"
        if value >= 1_000_000_000:
            return f"{value / 1_000_000_000:.1f}B".replace(".", ",")
        elif value >= 1_000_000:
            return f"{value / 1_000_000:.1f}M".replace(".", ",")
        elif value >= 1_000:
            return f"{value / 1_000:.1f}K".replace(".", ",")
        return str(int(value))
    except (TypeError, ValueError):
        return "N/A"
