from django import template

register = template.Library()

@register.filter
def intcomma_fa(value):
    """
    Format numbers with Persian comma separators.
    Example: 1500000 → 1٬500٬000
    """
    try:
        return "{:,}".format(int(value)).replace(",", "٬")
    except (ValueError, TypeError):
        return value