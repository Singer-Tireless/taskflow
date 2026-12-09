from django.urls import path

from users import views
from django.contrib.auth.views import LoginView, LogoutView
from .forms import CustomAuthenticationForm  

app_name = "users"

urlpatterns = [
    path("register/", views.register, name='register'),
    path("login/", LoginView.as_view(template_name='users/login.html', authentication_form=CustomAuthenticationForm), name='login'),
    path("logout/", LogoutView.as_view(), name='logout'),
]
