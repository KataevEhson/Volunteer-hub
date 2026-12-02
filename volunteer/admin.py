from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import Application, Category, Event, Fund, ItemDonation, MoneyDonation, Skill, User


@admin.register(User)
class VolunteerUserAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (
        ('Профиль', {'fields': ('phone', 'photo')}),
    )


admin.site.register(Category)
admin.site.register(Skill)
admin.site.register(Event)
admin.site.register(Application)
admin.site.register(Fund)
admin.site.register(MoneyDonation)
admin.site.register(ItemDonation)
