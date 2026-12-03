from django import template

from volunteer.views import admin_group


register = template.Library()
register.simple_tag(admin_group)
