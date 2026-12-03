from django import template

from volunteer.models import Category


register = template.Library()


@register.inclusion_tag('crud/category_menu.html')
def category_menu(request):
    return {
        'categories': Category.objects.all(),
        'selected_categories': request.GET,
        'category_search': request.resolver_match.url_name == 'find_categories',
    }
