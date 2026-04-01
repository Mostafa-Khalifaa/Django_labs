from django.urls import path
from .api_views import register, login, logout

urlpatterns = [
    path('register/', register, name='api-register'),
    path('login/',    login,    name='api-login'),
    path('logout/',   logout,   name='api-logout'),
]