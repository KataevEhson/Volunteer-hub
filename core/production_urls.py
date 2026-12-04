from django.conf import settings
from django.urls import re_path
from django.views.static import serve

from .urls import urlpatterns

urlpatterns = urlpatterns + [
    re_path(
        r'^media/(?P<path>(?:profiles|events|lessons)/[^/]+\.(?i:jpg|jpeg|png|gif|webp|avif|bmp|mp4|webm|mov|ogv))$',
        serve,
        {'document_root': settings.MEDIA_ROOT},
    ),
]
