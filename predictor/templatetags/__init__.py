from django import template

register = template.Library()

@register.filter
def add_commas(value):
    """Ajoute des virgules pour séparer les milliers"""
    try:
        return f"{int(value):,}".replace(',', ' ')
    except (ValueError, TypeError):
        return value