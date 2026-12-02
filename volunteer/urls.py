from django.urls import path

from .views import *


urlpatterns = [
    path('', profile, name='home'),
    path('register/', register, name='register'),
    path('login/', signin, name='login'),
    path('logout/', signout, name='logout'),
    path('profile/', profile, name='profile'),
    path('change_password/', change_password, name='change_password'),

    path('skill_list/', skill_list, name='skill_list'),

    path('event_list/', event_list, name='event_list'),
    path('event_detail/<int:pk>/', event_detail, name='event_detail'),
    path('event_create/', event_create, name='event_create'),
    path('event_update/<int:pk>/', event_update, name='event_update'),
    path('event_delete/<int:pk>/', event_delete, name='event_delete'),

    path('application_list/', application_list, name='application_list'),
    path('application_create/', application_create, name='application_create'),
    path('application_accept/<int:pk>/', application_accept, name='application_accept'),
    path('application_update/<int:pk>/', application_update, name='application_update'),
    path('application_delete/<int:pk>/', application_delete, name='application_delete'),

    path('funds/', fund_list, name='fund_list'),
    path('fund_create/', fund_create, name='fund_create'),
    path('donate_money/', fund_list),
    path('donate_items/', fund_list),
    path('donate_money/<int:pk>/', donate_money, name='donate_money'),
    path('donate_items/<int:pk>/', donate_items, name='donate_items'),
]
