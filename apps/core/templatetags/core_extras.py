from django import template

register = template.Library()


@register.simple_tag(takes_context=True)
def querystring(context, page_number):
    request = context["request"]
    q = request.GET.copy()
    q["page"] = str(page_number)
    return q.urlencode()
