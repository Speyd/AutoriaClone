from django.urls import path
from accounts.views.authentication import login, register
from accounts.views.profile import profile, settings

app_name = 'accounts'

urlpatterns = [
    path("auth/google/", login.google_login, name="google_login"),

    path('login/', login.login_view, name='login'),
    path('register/', register.register_view, name='register'),
    path('logout/', profile.logout_view, name='logout'),
    
    path('profile/', profile.profile_view, name='profile'),
    path("profile/settings/", settings.settings_view, name='profile_settings'),
]