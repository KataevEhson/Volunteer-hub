from django.urls import path
from django.views.generic import TemplateView

from .views import *


urlpatterns = [
    path('', profile, name='home'),
    path('about/', TemplateView.as_view(template_name='about.html'), name='about'),
    path('register/', register, name='register'),
    path('login/', signin, name='login'),
    path('logout/', signout, name='logout'),
    path('profile/', profile, name='profile'),
    path('edit_profile/', edit_profile, name='edit_profile'),
    path('change_password/', change_password, name='change_password'),

    path('skills/', skills, name='skills'),

    path('lessons/', lessons, name='lessons'),
    path('add_lesson/', add_lesson, name='add_lesson'),
    path('delete_lesson/<int:pk>/', delete_lesson, name='delete_lesson'),

    path('events/', events, name='events'),
    path('event/<int:pk>/', event, name='event'),
    path('add_event/', add_event, name='add_event'),
    path('edit_event/<int:pk>/', edit_event, name='edit_event'),
    path('delete_event/<int:pk>/', delete_event, name='delete_event'),

    path('applications/', applications, name='applications'),
    path('add_application/', add_application, name='add_application'),
    path('accept_application/<int:pk>/', accept_application, name='accept_application'),
    path('edit_application/<int:pk>/', edit_application, name='edit_application'),
    path('delete_application/<int:pk>/', delete_application, name='delete_application'),

    path('funds/', funds, name='funds'),
    path('add_fund/', add_fund, name='add_fund'),
    path('donate_money/', funds),
    path('donate_items/', funds),
    path('donate_money/<int:pk>/', donate_money, name='donate_money'),
    path('donate_items/<int:pk>/', donate_items, name='donate_items'),

    path('find_events/', find_events, name='find_events'),
    path('find_categories/', find_categories, name='find_categories'),
    path('find_skills/', find_skills, name='find_skills'),
    path('find_applications/', find_applications, name='find_applications'),
    path('find_participants/<int:pk>/', find_participants, name='find_participants'),
    path('find_funds/', find_funds, name='find_funds'),
    path('find_money/<int:pk>/', find_money, name='find_money'),
    path('find_items/<int:pk>/', find_items, name='find_items'),
]
