from django import template

register = template.Library()


@register.simple_tag(takes_context=True)
def loc(context, obj, field_name, default=''):
    if obj is None:
        return default

    lang = 'en'
    if hasattr(context, 'request') and context.request:
        # URL-based language — set by the with_lang decorator
        lang = getattr(context.request, 'lang', 'en')

    if lang in ('fr', 'de'):
        val = getattr(obj, f'{field_name}_{lang}', None)
        if val:
            return val

    return getattr(obj, field_name, '') or default