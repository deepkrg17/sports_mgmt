from django import template
from django.utils.safestring import mark_safe

register = template.Library()


@register.filter
def is_it(arg, value):
    res = f"value='{value}'"
    if value == arg:
        res += " selected"
    return mark_safe(res)
