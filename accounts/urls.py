from atexit import register

from django.urls import path

from accounts.views.authentication import login

urlpatterns = [
    path("auth/google/", login.google_login, name="google_login"),

    path('login/', login.login_view, name='login'),
    path('register/', register.register_view, name='register'),
]