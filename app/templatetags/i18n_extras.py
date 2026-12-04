from django import template

register = template.Library()


@register.simple_tag(takes_context=True)
def loc(context, obj, field_name, default=''):
    """Return the localized value of a field, falling back to default."""
    if obj is None:
        return default
    lang = 'en'
    if hasattr(context, 'request') and context.request:
        lang = context.request.session.get('lang', 'en')
    if lang in ('fr', 'de'):
        val = getattr(obj, f'{field_name}_{lang}', None)
        if val:
            return val
    val = getattr(obj, field_name, '') or ''
    return val or default