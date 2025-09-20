from django import template

register = template.Library()

@register.filter
def get_sub_content(value):
    if  len(value) > 50:
        return value[:50]+"..."
    return value
