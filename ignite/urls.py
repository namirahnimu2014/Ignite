"""
URL configuration for ignite project.
...
"""
from django.contrib import admin
from django.urls import path, include
from accounts.views import login_view

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', login_view, name='login'),
    path('', include('accounts.urls')),
    path('academics/', include('academics.urls')),
    path('assessments/', include('assessments.urls')),
]