from django.contrib import admin
from django.contrib.auth import views as auth_views
from core.views import register
from django.urls import path, include

from core.views import index, plans

urlpatterns = [
    path('', index, name='index'),
    path('login/', auth_views.LoginView.as_view(template_name='core/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('register/', register, name='register'),
    path('plans/', plans, name='plans'),
    path('', include('core.urls')),
    path('admin/', admin.site.urls),
    path('logout/', auth_views.LogoutView.as_view(), name='logout')
]
